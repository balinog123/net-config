def test_missing_history_returns_404(api):
    response = api.get("/history/123")
    assert response.status_code == 404
    assert response.json() == {"detail": "History entry not found"}
