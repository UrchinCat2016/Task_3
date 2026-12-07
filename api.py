import allure
import requests

import urls


class StellarApi:
    def __init__(self):
        self.created_users = []

    @allure.step("Подготовить авторизацию запроса")
    def headers(self, user):
        return {"Authorization": user.access_token} if user else {}

    @allure.step("Зарегистрировать пользователя")
    def register(self, user, omitted_field=None):
        payload = user.payload()
        payload.pop(omitted_field, None)
        response = requests.post(urls.REGISTER, json=payload, timeout=20)
        if response.ok and response.json().get("accessToken"):
            user.access_token = response.json()["accessToken"]
            self.created_users.append(user)
        return response

    @allure.step("Удалить тестового пользователя")
    def delete_user(self, user):
        return requests.delete(urls.USER, headers=self.headers(user), timeout=20)

    @allure.step("Получить ингредиенты")
    def get_ingredients(self):
        return requests.get(urls.INGREDIENTS, timeout=20)

    @allure.step("Создать заказ")
    def create_order(self, ingredients, user=None):
        return requests.post(
            urls.ORDERS, headers=self.headers(user),
            json={"ingredients": ingredients}, timeout=30,
        )

    @allure.step("Удалить созданных в тесте пользователей")
    def cleanup(self):
        errors = []
        for user in reversed(self.created_users):
            try:
                self.delete_user(user).raise_for_status()
            except requests.RequestException as error:
                errors.append(type(error).__name__)
        if errors:
            raise RuntimeError(f"Ошибка очистки пользователей: {errors}")
