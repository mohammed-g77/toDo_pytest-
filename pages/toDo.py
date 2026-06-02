import pytest
from playwright.sync_api import Page, expect, Locator
 
 

# Page Object
 
class TodoPage:
    """Encapsulates all interactions with the TodoMVC React app."""
 
    URL = "https://todomvc.com/examples/react/dist/#/"
 
    def __init__(self, page: Page) -> None:
        self._page = page
        self._input = page.get_by_test_id("text-input")
        self.todo_list = page.get_by_test_id("todo-list")
 
    def goto(self) -> None:
        self._page.goto(self.URL)
 
  
    # Actions
  
    def add_todo(self, text: str) -> None:
        self._input.click()
        self._input.fill(text)
        self._input.press("Enter")
 
    def add_todos(self, *texts: str) -> None:
        for text in texts:
            self.add_todo(text)
 
    def complete_todo(self, text: str) -> None:
        (
            self._page.get_by_role("listitem")
            .filter(has_text=text)
            .get_by_test_id("todo-item-toggle")
            .check()
        )
 
    def filter_all(self) -> None:
        self._page.get_by_role("link", name="All").click()
 
    def filter_active(self) -> None:
        self._page.get_by_role("link", name="Active").click()
 
    def filter_completed(self) -> None:
        self._page.get_by_role("link", name="Completed").click()
 
    def clear_completed(self) -> None:
        self._page.get_by_role("button", name="Clear completed").click()

    def items(self) -> Locator:
        return self._page.locator(".todo-list li")