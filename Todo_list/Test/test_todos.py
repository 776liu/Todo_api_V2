import pytest


def test_creat_todo(client):
    response = client.post("/todos/",
                           json={"title": "Test Todo",
                                 "description": "This is a test todo"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Todo"
    assert data["description"] == "This is a test todo"
    assert data["completed"] == False
    assert "id" in data

def test_get_todos(client):
    response = client.get("/todos/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list) # 确定返回的是列表

def test_get_todo(client):
    """获取单条数据"""
    create_response = client.post("/todos/",
                          json={"title": "Test Todo",
                                 "description": "This is a test todo"})
    todo_id = create_response.json()["id"]
    response = client.get(f"/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == todo_id
    assert data["title"] == "Test Todo"

def test_get_todo_with_keyword(client):
    """搜索关键字"""
    create_response = client.post("/todos/",
                                  json={"title": "Test Todo with_key",
                                        "description": "Keyword test"})
    response = client.get(f"/todos/?keyword=with_key")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for todo in data:
        assert "Test Todo with_key" in todo["title"]

def test_get_todos_with_completed(client):
    """筛选完成状态"""
    create_response1 = client.post("/todos/",
                                 json={"title": "Completed Todo",
                                       "description": "Done",
                                       "completed": True})
    create_response2 = client.post("/todos/",
                                  json={"title": "Incomplete Todo",
                                        "description": "Not done",
                                        "completed": False})
    response = client.get(f"/todos/?completed=true") # 路由中的布尔值是小写
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    # 列表中所有待办的 completed 字段都是 True
    for todo in data:
        assert todo["completed"] == True

def test_update_todo(client):
    create_response = client.post("/todos/",
                          json={"title": "Update Todo",
                                 "description": "Before Todo"})
    todo_id = create_response.json()["id"]
    response = client.put(f"/todos/{todo_id}",
                           json={"title": "Updated Todo",
                                  "description": "Updated Todo",
                                  "completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Todo"
    assert data["completed"] == True

def test_partial_update_todo(client):
    """只更新一些字段"""
    create_response = client.post("/todos/",
                                  json={"title": "Before Todo",
                                        "description": "Just partial update"})
    todo_id = create_response.json()["id"]
    response = client.put(f"/todos/{todo_id}",
                            json={"title": "Partial Update Todo"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Partial Update Todo"
    assert data["description"] == "Just partial update"

def test_delete_todo(client):
    create_response = client.post("/todos/",
                                  json={"title": "Delete Todo",
                                         "description": "going to delete this todo"})
    todo_id = create_response.json()["id"]
    response = client.delete(f"/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Todo deleted successfully"

# 无效数据422
def test_invalid_data(client):
    response = client.post("/todos/",
                          json={})
    assert response.status_code == 422

# 不存在的id

def test_get_nonexist_todo(client):
    """获取不存在的id"""
    response = client.get("/todos/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Todo not found"

def test_update_nonexist_todo(client):
    """更新不存在的id"""
    response = client.put("/todos/999",
                          json={"title": "Nonexist todo"})
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Todo not found"

def test_delete_nonexist_todo(client):
    """获取不存在的id"""
    response = client.delete("/todos/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Todo not found"