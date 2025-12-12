"""
Home Page Object
"""
from pages.base_page import BasePage
from playwright.async_api import Page


class HomePage(BasePage):
    """Page object for home page"""

    # Selectors
    LOGOUT_BUTTON = 'button:has-text("Logout")'
    USER_PROFILE = '.user-profile'
    WELCOME_TEXT = 'h1:has-text("Welcome")'
    NAVIGATION_MENU = '.navigation-menu'

    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    async def is_user_logged_in(self) -> bool:
        """Check if user is logged in"""
        return await self.is_visible(self.LOGOUT_BUTTON)

    async def logout(self) -> None:
        """Logout from application"""
        await self.click(self.LOGOUT_BUTTON)

    async def is_welcome_text_visible(self) -> bool:
        """Check if welcome text is visible"""
        return await self.is_visible(self.WELCOME_TEXT)

    async def get_welcome_text(self) -> str:
        """Get welcome text"""
        return await self.get_text(self.WELCOME_TEXT)

    async def is_user_profile_visible(self) -> bool:
        """Check if user profile is visible"""
        return await self.is_visible(self.USER_PROFILE)
