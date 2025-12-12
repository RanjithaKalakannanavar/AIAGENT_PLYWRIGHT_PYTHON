"""
Base Page class - provides common methods for all page objects
"""
from playwright.async_api import Page, Locator
from typing import Optional


class BasePage:
    """Base class for all page objects"""

    def __init__(self, page: Page):
        self.page = page

    async def navigate(self, url: str) -> None:
        """Navigate to a specific URL"""
        await self.page.goto(url)

    async def find_element(self, selector: str) -> Locator:
        """Find an element by selector"""
        return self.page.locator(selector)

    async def fill_text(self, selector: str, text: str) -> None:
        """Fill text input field"""
        await self.page.fill(selector, text)

    async def click(self, selector: str) -> None:
        """Click on an element"""
        await self.page.click(selector)

    async def get_text(self, selector: str) -> str:
        """Get text content of an element"""
        return await self.page.text_content(selector)

    async def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return await self.page.locator(selector).is_visible()

    async def is_enabled(self, selector: str) -> bool:
        """Check if element is enabled"""
        return await self.page.locator(selector).is_enabled()

    async def wait_for_element(self, selector: str, timeout: int = 5000) -> None:
        """Wait for element to be visible"""
        await self.page.wait_for_selector(selector, timeout=timeout)

    async def take_screenshot(self, path: str) -> None:
        """Take a screenshot of the page"""
        await self.page.screenshot(path=path)

    async def get_title(self) -> str:
        """Get page title"""
        return await self.page.title()

    async def get_url(self) -> str:
        """Get current page URL"""
        return self.page.url
