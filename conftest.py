"""
Pytest configuration and fixtures
"""
import pytest
import os
from typing import AsyncGenerator
from pathlib import Path
from dotenv import load_dotenv
from playwright.async_api import async_playwright, Browser, BrowserContext, Page

# Load environment variables
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)


@pytest.fixture(scope="session")
def browser_type():
    """Get browser type from environment"""
    return os.getenv("BROWSER_TYPE", "chromium")


@pytest.fixture(scope="session")
def headless():
    """Get headless mode from environment"""
    return os.getenv("HEADLESS", "true").lower() == "true"


@pytest.fixture(scope="session")
def base_url():
    """Get base URL from environment"""
    return os.getenv("BASE_URL", "https://rahulshettyacademy.com/loginpagePractise/")


@pytest.fixture(scope="session")
async def browser():
    """Create browser instance"""
    async with async_playwright() as p:
        browser_type = os.getenv("BROWSER_TYPE", "chromium")
        headless = os.getenv("HEADLESS", "true").lower() == "true"
        
        if browser_type.lower() == "firefox":
            browser = await p.firefox.launch(headless=headless)
        elif browser_type.lower() == "webkit":
            browser = await p.webkit.launch(headless=headless)
        else:
            browser = await p.chromium.launch(headless=headless)
        
        yield browser
        await browser.close()


@pytest.fixture
async def context(browser: Browser) -> AsyncGenerator[BrowserContext, None]:
    """Create browser context"""
    context = await browser.new_context()
    yield context
    await context.close()


@pytest.fixture
async def page(context: BrowserContext) -> AsyncGenerator[Page, None]:
    """Create a new page"""
    page = await context.new_page()
    yield page
    await page.close()
