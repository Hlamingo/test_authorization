from pages.authorization_page import AuthorizationPage
import pytest
import allure

params = [
    pytest.param({"username": "standard_user", "pwd": "secret_sauce"}, marks = [pytest.mark.positive],id = "Successful authorization"),
    pytest.param({"username": "", "pwd": ""},  marks=[pytest.mark.negative, pytest.mark.xfail], id="Empty username and password"),
    pytest.param({"username": "", "pwd": "secret_sauce"},  marks=[pytest.mark.negative, pytest.mark.xfail], id="Empty username"),
    pytest.param({"username": "standard_user", "pwd": ""},  marks=[pytest.mark.negative, pytest.mark.xfail], id="Empty password"),
    pytest.param({"username": "locked_out_user", "pwd": "secret_sauce"}, marks=[pytest.mark.negative, pytest.mark.xfail], id="Locked out user")
]

@pytest.fixture(scope="class", params=params)
def test_data(request):
    username, pwd = request.param["username"], request.param["pwd"]
    return username, pwd

@allure.feature("Проверка авторизации")
class TestAuthorizationPage:

    @pytest.fixture(autouse=True)
    def setup(self, browser, test_data):
        self.auth_page = AuthorizationPage(browser)
        self.username, self.pwd = test_data

    @allure.title("Вход в учётную запись")
    def test_authorization(self):
        self.auth_page.open_auth_page()
        self.auth_page.enter_username(self.username)
        self.auth_page.enter_password(self.pwd)
        self.auth_page.click_login_button()
        self.auth_page.check_error_message()
        self.auth_page.check_url_changed()
        self.auth_page.check_item_list_available()

