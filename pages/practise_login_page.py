"""
Rahul Shetty Academy Practice Login Page Object
"""
from pages.base_page import BasePage
from playwright.async_api import Page


class PractiseLoginPage(BasePage):
    """Page object for Rahul Shetty Academy login practice page"""

    # Selectors for login page
    USERNAME_INPUT = 'input[name="username"]'
    PASSWORD_INPUT = 'input[name="password"]'
    LOGIN_BUTTON = 'input[value="Login"]'
    ERROR_MESSAGE = '.error'
    SIGN_IN_FIRST_TIME = 'input[type="checkbox"]'

    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    async def navigate_to_login(self) -> None:
        """Navigate to practice login page"""
        await self.navigate("https://rahulshettyacademy.com/loginpagePractise/")

    async def sign_in(self, username: str, password: str) -> None:
        """Sign in with username and password"""
        await self.fill_text(self.USERNAME_INPUT, username)
        await self.fill_text(self.PASSWORD_INPUT, password)
        await self.click(self.LOGIN_BUTTON)

    async def get_error_message(self) -> str:
        """Get error message if login failed"""
        return await self.get_text(self.ERROR_MESSAGE)

    async def is_error_visible(self) -> bool:
        """Check if error message is visible"""
        return await self.is_visible(self.ERROR_MESSAGE)

    async def check_sign_in_first_time(self) -> None:
        """Check the sign in first time checkbox"""
        await self.click(self.SIGN_IN_FIRST_TIME)

    async def wait_for_login_button(self, timeout: int = 5000) -> None:
        """Wait for login button to be visible"""
        await self.wait_for_element(self.LOGIN_BUTTON, timeout=timeout)
