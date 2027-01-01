"""Exercise GNSS publication route checks against bounded synthetic artifacts."""
import importlib.util
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('gnss_publication_routes', ROOT / 'configs/docs/verify_publication_routes.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PublicationRouteTests(unittest.TestCase):
    def setUp(self):
        parent = ROOT / 'artifacts/tests/publication-routes'
        parent.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=parent)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.site = self.root / 'site'
        self.site.mkdir()
        self.manifest = self.root / 'manifest.json'
        self.write('index.html', b'root')
        for route in module.ROUTES:
            self.write(route + 'index.html', route.encode())
        self.write('search/search_index.json', json.dumps({'docs': [{'location': route} for route in module.ROUTES]}).encode())
        self.write('sitemap.xml', ('<urlset>' + ''.join('<url><loc>' + module.SITE_URL + route + '</loc></url>' for route in module.ROUTES) + '</urlset>').encode())
        self.rows = []
        for path in sorted(self.site.rglob('*')):
            if path.is_file():
                data = path.read_bytes()
                self.rows.append({'path': path.relative_to(self.site).as_posix(), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
        self.save()

    def write(self, name, data):
        path = self.site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def save(self, **overrides):
        self.manifest.write_text(json.dumps({'schema': 2, 'site_url': module.SITE_URL, 'bundle_sha256': 'fixture', 'files': self.rows, **overrides}))

    def test_verified_routes_are_selected(self):
        self.assertEqual(module.verify(self.site, self.manifest)['routes'], list(module.ROUTES))

    def test_changed_or_missing_route_is_rejected(self):
        for route in module.ROUTES:
            with self.subTest(route=route):
                path = self.site / route / 'index.html'
                original = path.read_bytes()
                path.write_bytes(b'changed')
                with self.assertRaises(ValueError):
                    module.verify(self.site, self.manifest)
                path.unlink()
                with self.assertRaises(ValueError):
                    module.verify(self.site, self.manifest)
                path.write_bytes(original)

    def test_duplicate_manifest_or_wrong_site_is_rejected(self):
        self.save(files=self.rows + [self.rows[0]])
        with self.assertRaises(ValueError):
            module.verify(self.site, self.manifest)
        self.save(site_url='https://bijux.io/other/')
        with self.assertRaises(ValueError):
            module.verify(self.site, self.manifest)

    def test_missing_search_route_is_rejected_even_with_matching_file_hash(self):
        self.write('search/search_index.json', b'{"docs": []}')
        path = self.site / 'search/search_index.json'
        for row in self.rows:
            if row['path'] == 'search/search_index.json':
                data = path.read_bytes()
                row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        self.save()
        with self.assertRaisesRegex(ValueError, 'search'):
            module.verify(self.site, self.manifest)


if __name__ == '__main__':
    unittest.main()
