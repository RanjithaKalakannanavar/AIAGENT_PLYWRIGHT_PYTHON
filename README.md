# Playwright Python Project with Page Object Model

This is a Playwright automation framework using Python with the Page Object Model (POM) design pattern.

## Project Structure

```
AIAgent/
├── pages/                 # Page Object Classes
│   ├── __init__.py
│   ├── base_page.py      # Base class with common methods
│   ├── login_page.py     # Login page object
│   └── home_page.py      # Home page object
├── tests/                 # Test files
│   ├── __init__.py
│   ├── test_login.py     # Login tests
│   └── test_home.py      # Home page tests
├── conftest.py           # Pytest configuration and fixtures
├── pytest.ini            # Pytest settings
├── requirements.txt      # Project dependencies
├── .env.example          # Environment variables example
└── README.md            # This file
```

## Installation

1. **Clone or navigate to the project directory**

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install
   ```

## Configuration

1. **Create `.env` file from `.env.example`**
   ```bash
   cp .env.example .env
   ```

2. **Update `.env` with your configuration**
   ```
   BASE_URL=https://example.com
   BROWSER_TYPE=chromium
   HEADLESS=true
   TIMEOUT=30000
   ```

## Running Tests

### Run all tests
```bash
pytest
```

### Run specific test file
```bash
pytest tests/test_login.py
```

### Run specific test
```bash
pytest tests/test_login.py::TestLogin::test_successful_login
```

### Run with verbose output
```bash
pytest -v
```

### Run with headed mode (see browser)
```bash
pytest -v --headed
```

### Run tests by marker
```bash
# Run only smoke tests
pytest -m smoke

# Run only ui tests
pytest -m ui
```

## Page Object Model Pattern

### BasePage
The `BasePage` class contains common functionality used across all pages:
- Navigation
- Finding elements
- Filling text inputs
- Clicking elements
- Getting text content
- Checking visibility and enabled state
- Waiting for elements
- Taking screenshots

### Page Objects
Each page object (LoginPage, HomePage, etc.) inherits from `BasePage` and:
- Defines selectors specific to that page
- Contains methods representing user interactions
- Encapsulates page-specific logic

### Tests
Tests use page objects to:
- Interact with pages in a clear, readable way
- Avoid direct selector usage
- Maintain tests even when selectors change
- Follow the Arrange-Act-Assert pattern

## Example Test

```python
async def test_successful_login(self, page: Page, base_url: str):
    # Arrange
    login_page = LoginPage(page)
    
    # Act
    await login_page.navigate(f"{base_url}/login")
    await login_page.login("testuser", "password123")
    
    # Assert
    home_page = HomePage(page)
    assert await home_page.is_user_logged_in()
```

## Best Practices

1. **Use Page Objects**: Always access elements through page objects
2. **Selectors**: Keep selectors in page classes, not in tests
3. **Waits**: Use proper waits instead of sleeps
4. **Fixtures**: Use pytest fixtures for setup and teardown
5. **Assertions**: Use clear, meaningful assertions
6. **Documentation**: Document complex test scenarios

## Adding New Pages

1. Create a new file in `pages/` directory
2. Inherit from `BasePage`
3. Define page-specific selectors
4. Implement methods for user interactions

Example:
```python
from pages.base_page import BasePage
from playwright.async_api import Page

class NewPage(BasePage):
    ELEMENT_SELECTOR = 'selector'
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    async def interact_with_element(self):
        await self.click(self.ELEMENT_SELECTOR)
```

## Troubleshooting

- **Tests timing out**: Increase `TIMEOUT` in `.env`
- **Browser not found**: Run `playwright install`
- **Import errors**: Ensure you're in the correct directory and virtual environment is activated
- **Async errors**: Ensure all async functions use `await`

## Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

## License

This project is provided as-is for testing and automation purposes.
