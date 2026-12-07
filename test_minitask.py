import pytest

from minitask import add_task, remove_task, count_tasks, search_tasks


# Normal Tests

def test_add_task():
    tasks = []
    add_task(tasks, "Study Python")
    assert tasks == ["Study Python"]


def test_count_tasks():
    tasks = ["Study", "Programming", "Math"]
    assert count_tasks(tasks) == 3


def test_remove_task():
    tasks = ["Study", "Math"]
    result = remove_task(tasks, "Study")
    assert result is True
    assert tasks == ["Math"]


# Edge Case Tests

def test_add_empty_task():
    tasks = []
    with pytest.raises(ValueError):
        add_task(tasks, "")


def test_add_spaces_task():
    tasks = []
    with pytest.raises(ValueError):
        add_task(tasks, "   ")


def test_search_case_insensitive():
    tasks = ["Study Python", "Learn Java"]
    results = search_tasks(tasks, "python")
    assert results == ["Study Python"]


# Exception Tests

def test_add_none_task():
    tasks = []
    with pytest.raises(ValueError):
        add_task(tasks, None)


def test_remove_missing_task():
    tasks = ["Study Python"]
    result = remove_task(tasks, "Math")
    assert result is False
    assert tasks == ["Study Python"]