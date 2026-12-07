import pytest

from minitask import add_task, remove_task, count_tasks, search_tasks


# Fixture: Prepare tasks for testing
@pytest.fixture
def sample_tasks():
    return ["Study Python", "Learn Java", "Study Math"]


# Normal Tests

def test_add_task():
    tasks = []
    add_task(tasks, "Study Python")
    assert tasks == ["Study Python"]


def test_count_tasks(sample_tasks):
    assert count_tasks(sample_tasks) == 3


def test_remove_task(sample_tasks):
    result = remove_task(sample_tasks, "Learn Java")
    assert result is True
    assert "Learn Java" not in sample_tasks


# Parametrize Tests

@pytest.mark.parametrize("title", ["", "   ", None])
def test_invalid_task_titles(title):
    tasks = []
    with pytest.raises(ValueError):
        add_task(tasks, title)


@pytest.mark.parametrize(
    "keyword, expected",
    [
        ("python", ["Study Python"]),
        ("JAVA", ["Learn Java"]),
        ("Math", ["Study Math"]),
        ("HTML", [])
    ]
)
def test_search_tasks(sample_tasks, keyword, expected):
    assert search_tasks(sample_tasks, keyword) == expected


# Exception Tests

def test_remove_missing_task(sample_tasks):
    result = remove_task(sample_tasks, "HTML")
    assert result is False


def test_add_task_with_spaces():
    tasks = []
    add_task(tasks, "  Study Python  ")
    assert tasks == ["Study Python"]