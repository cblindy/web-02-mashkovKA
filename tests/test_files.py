import os


# changed test, due to its invalidity.
# we expect manage.py at root of dir
def test_project_folder_in_place(root_dir, project_dirname):
    manage_fpath = os.path.join(root_dir, 'manage.py')
    assert os.path.isfile(manage_fpath), (
        f'Не найден файл `{manage_fpath}`. '
        'Убедитесь, что структура проекта соответствует заданию.'
    )
