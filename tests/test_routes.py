"""
Counter Service API tests

Run with:
  nosetests -v --with-spec --spec-color
"""
from unittest import TestCase
from service import app
from service.common import status
from service.routes import reset_counters


class CounterTest(TestCase):
    """Counter Service tests"""

    def setUp(self):
        self.client = app.test_client()
        reset_counters()

    def test_index(self):
        """It should return the service info"""
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["name"], "Counter Service")

    def test_health(self):
        """It should be healthy"""
        resp = self.client.get("/health")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["status"], "OK")

    def test_create_counter(self):
        """It should create a counter"""
        resp = self.client.post("/counters/foo")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(resp.get_json()["counter"], 0)

    def test_duplicate_counter(self):
        """It should not create a duplicate counter"""
        self.client.post("/counters/bar")
        resp = self.client.post("/counters/bar")
        self.assertEqual(resp.status_code, status.HTTP_409_CONFLICT)

    def test_list_counters(self):
        """It should list all counters"""
        self.client.post("/counters/a")
        self.client.post("/counters/b")
        resp = self.client.get("/counters")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resp.get_json()), 2)

    def test_read_counter(self):
        """It should read a counter"""
        self.client.post("/counters/baz")
        resp = self.client.get("/counters/baz")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["counter"], 0)

    def test_read_missing_counter(self):
        """It should return 404 for a missing counter"""
        resp = self.client.get("/counters/missing")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_counter(self):
        """It should increment a counter"""
        self.client.post("/counters/hits")
        resp = self.client.put("/counters/hits")
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.get_json()["counter"], 1)

    def test_update_missing_counter(self):
        """It should not update a missing counter"""
        resp = self.client.put("/counters/missing")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_counter(self):
        """It should delete a counter"""
        self.client.post("/counters/temp")
        resp = self.client.delete("/counters/temp")
        self.assertEqual(resp.status_code, status.HTTP_204_NO_CONTENT)
        resp = self.client.get("/counters/temp")
        self.assertEqual(resp.status_code, status.HTTP_404_NOT_FOUND)

    def test_method_not_allowed(self):
        """It should not allow PATCH on the counters list"""
        resp = self.client.patch("/counters")
        self.assertEqual(resp.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
