import pytest
from playwright.sync_api import Page, expect
# pyrefly: ignore [missing-import]
from pages.toDo import TodoPage


@pytest.fixture()
def todo_page(page: Page) -> TodoPage:
    tp = TodoPage(page)
    tp.goto()
    return tp

def test_todo_app(todo_page: TodoPage) -> None:
   
    todo_page.add_todos("buy grocery", "go for walk", "rest", "play")
 

    todo_page.complete_todo("rest")
    todo_page.complete_todo("buy grocery")
 

    todo_page.filter_active()
    todo_page.filter_completed()
    todo_page.filter_active()
 
    expect(todo_page._page.get_by_text("play")).to_be_visible()
    expect(todo_page.todo_list).to_contain_text("go for walk")
 
    todo_page.filter_all()
    todo_page.clear_completed()
 
    expect(todo_page.items()).to_have_count(2)