
def test_couple_not_found(client):
    response = client.get("/couples/99999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Пара не найдена"}

def test_create_couple_empty_title(client):
    response = client.post("/couples", json = {"title" :  "" })
    assert response.status_code == 422

def test_create_couple(client):
    response = client.post("/couples", json = {"title" :  "string" })
    assert response.status_code == 201
    assert response.json()["title"] == "string"

def test_create_idea_for_couple(client):
    response = client.post("/couples", json = {"title" :  "name+name" })
    assert response.status_code == 201
    response = client.post("/ideas", json = {"title" :  "idea" , "couple_id" : 1})
    assert response.status_code == 201
    prov = client.get("/couples/1/ideas")
    assert len(prov.json()) == 1
    assert prov.json()[0]["title"] == "idea"

def test_create_idea_couple_not_found(client):
    response = client.post("/ideas", json = {"title" :  "idea" , "couple_id" : 99} )    
    assert response.status_code == 404
    assert response.json() == {"detail" : "Такой пары пока  нет"}

def test_patch_goal_changes_only_sent_fields(client): 
    response_couple = client.post("/couples",json = {"title" :  "name+name"})
    assert response_couple.status_code == 201
    response_goal = client.post("/goals", json = {"title" :  "goal" , "description" : "description", "couple_id" : 1} )    
    assert response_goal.status_code == 201
    response_patch = client.patch("/goals/1", json = {"is_done" : True})
    assert response_patch.json()["is_done"] == True
    assert response_patch.json()["description"] == "description"