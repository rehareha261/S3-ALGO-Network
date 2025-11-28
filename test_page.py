import pytest
from page import Page
from datetime import datetime

def test_page_metadata():
    domain = "example.com"
    size = 1024
    category = "Blog"
    language = "English"
    
    page = Page(domain, size, category, language)

    assert page.domain == domain
    assert page.size == size
    assert page.category == category
    assert page.language == language
    assert isinstance(page.creation_date, datetime)

    metadata = page.get_metadata()
    assert metadata['domain'] == domain
    assert metadata['size'] == size
    assert metadata['category'] == category
    assert metadata['language'] == language
    assert isinstance(metadata['creation_date'], datetime)