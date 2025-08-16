from playwright import sync_playwright


def test_search_functionality():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Navigate to the search page
        page.goto("https://example.com/search")
        
        # Perform a search
        search_input = page.query_selector("input[name='q']")
        search_input.fill("Playwright testing")
        search_input.press("Enter")
        
        # Wait for results to load
        page.wait_for_selector(".search-results")
        
        # Verify that results are displayed
        results = page.query_selector_all(".search-result-item")
        assert len(results) > 0, "No search results found"
        
        # Check the first result contains expected text
        first_result_text = results[0].inner_text()
        assert "Playwright" in first_result_text, "First result does not contain 'Playwright'"
        
        browser.close()