import pytest
from pydantic import ValidationError
from app.schemas import TaskCreate, TaskUpdate


def test_valid_task_title():
    task = TaskCreate(title="  Learn Python  ")
    assert task.title == "Learn Python"


def test_reject_blank_task_title():
    with pytest.raises(ValidationError):
        TaskCreate(title="   ")


def test_valid_task_update():
    task = TaskUpdate(title="  Finish project  ")
    assert task.title == "Finish project"


def test_update_without_title():
    task = TaskUpdate(completed=True)
    assert task.title is None
