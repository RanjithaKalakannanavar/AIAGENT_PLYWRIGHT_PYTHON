"""
Login Page Object
"""
from pages.base_page import BasePage
from playwright.async_api import Page


class LoginPage(BasePage):
    """Page object for login page"""

    # Selectors
    USERNAME_INPUT = 'input[name="username"]'
    PASSWORD_INPUT = 'input[name="password"]'
    LOGIN_BUTTON = 'button[type="submit"]'
    ERROR_MESSAGE = '.error-message'
    WELCOME_MESSAGE = '.welcome-message'

    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    async def login(self, username: str, password: str) -> None:
        """Login with username and password"""
        await self.fill_text(self.USERNAME_INPUT, username)
        await self.fill_text(self.PASSWORD_INPUT, password)
        await self.click(self.LOGIN_BUTTON)

    async def get_error_message(self) -> str:
        """Get error message if login failed"""
        return await self.get_text(self.ERROR_MESSAGE)

    async def is_error_visible(self) -> bool:
        """Check if error message is visible"""
        return await self.is_visible(self.ERROR_MESSAGE)

    async def wait_for_welcome_message(self, timeout: int = 5000) -> None:
        """Wait for welcome message after successful login"""
        await self.wait_for_element(self.WELCOME_MESSAGE, timeout=timeout)
