import json

from app import create_app


class TestIndex:
    def setup_method(self):
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

    def test_get_index_returns_200(self):
        response = self.client.get("/")
        assert response.status_code == 200

    def test_get_index_returns_html(self):
        response = self.client.get("/")
        assert "ポモドーロ" in response.data.decode("utf-8")


class TestGetStats:
    def setup_method(self):
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

    def test_get_stats_returns_200(self):
        response = self.client.get("/api/stats")
        assert response.status_code == 200

    def test_get_stats_returns_json(self):
        response = self.client.get("/api/stats")
        assert response.content_type == "application/json"

    def test_get_stats_initial_values(self):
        response = self.client.get("/api/stats")
        data = json.loads(response.data)
        assert data == {"count": 0, "total_minutes": 0}

    def test_get_stats_after_post(self):
        self.client.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 25}),
            content_type="application/json",
        )
        response = self.client.get("/api/stats")
        data = json.loads(response.data)
        assert data == {"count": 1, "total_minutes": 25}


class TestPostStats:
    def setup_method(self):
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

    def test_post_stats_returns_201(self):
        response = self.client.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 25}),
            content_type="application/json",
        )
        assert response.status_code == 201

    def test_post_stats_returns_updated_stats(self):
        response = self.client.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 25}),
            content_type="application/json",
        )
        data = json.loads(response.data)
        assert data == {"count": 1, "total_minutes": 25}

    def test_post_stats_default_duration(self):
        response = self.client.post(
            "/api/stats",
            data=json.dumps({}),
            content_type="application/json",
        )
        data = json.loads(response.data)
        assert data == {"count": 1, "total_minutes": 25}

    def test_post_stats_custom_duration(self):
        response = self.client.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 15}),
            content_type="application/json",
        )
        data = json.loads(response.data)
        assert data == {"count": 1, "total_minutes": 15}

    def test_post_stats_multiple(self):
        self.client.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 25}),
            content_type="application/json",
        )
        response = self.client.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 25}),
            content_type="application/json",
        )
        data = json.loads(response.data)
        assert data == {"count": 2, "total_minutes": 50}


class TestAppIsolation:
    def test_separate_apps_have_independent_stores(self):
        app1 = create_app({"TESTING": True})
        app2 = create_app({"TESTING": True})
        client1 = app1.test_client()
        client2 = app2.test_client()

        client1.post(
            "/api/stats",
            data=json.dumps({"duration_minutes": 25}),
            content_type="application/json",
        )

        response = client2.get("/api/stats")
        data = json.loads(response.data)
        assert data == {"count": 0, "total_minutes": 0}
