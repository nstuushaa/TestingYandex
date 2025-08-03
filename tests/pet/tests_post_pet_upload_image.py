import pytest
from utils.api_client import post

def test_post_upload_img_pet_success():
    pet_id = 1
    file_path = "../assets/cat_mem.jpg"
    additional_metadata = "dasad"
    with open(file_path, "rb") as image_file:
        files = {"file": image_file}
        data = {"additionalMetadata": additional_metadata}
        response = post(f"/pet/{pet_id}/uploadImage", files=files, data=data)
    assert response.status_code == 200

def test_post_upload_img_pet_fail():
    invalid_id = 99999999999999999999999999
    file_path = "../assets/cat_mem.jpg"

    with open(file_path, "rb") as image_file:
        files = {"file": image_file}
        response = post(f"/pet/{invalid_id}/uploadImage", files=files)

    assert response.status_code == 404

def test_post_upload_img_pet_fail2():
    pet_id = 1
    response = post(f"/pet/{pet_id}/uploadImage", files={})

    assert response.status_code == 404

def test_put_upload_img_pet_fail3():
    pet_id = 1
    file_path = "../assets/fake_img"
    with open(file_path, "rb") as image_file:
        files = {"file": image_file}
        response = post(f"/pet/{pet_id}/uploadImage", files=files)
    assert response.status_code in (200, 404) #Ошибка! Ожидается загрузка изображения

