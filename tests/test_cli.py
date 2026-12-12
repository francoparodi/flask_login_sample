from login_sample.models import User


def test_init_db_with_demo_users(app):
    result = app.test_cli_runner().invoke(args=["init-db", "--drop", "--demo"])
    assert result.exit_code == 0, result.output
    assert User.by_username("admin").is_admin
    assert not User.by_username("user").is_admin


def test_init_db_is_idempotent(app):
    runner = app.test_cli_runner()
    runner.invoke(args=["init-db", "--demo"])
    result = runner.invoke(args=["init-db", "--demo"])
    assert result.exit_code == 0
    assert User.admin_count() == 1


def test_create_admin(app):
    result = app.test_cli_runner().invoke(
        args=["create-admin", "root", "Root@Example.com"], input="pa55word!\npa55word!\n"
    )
    assert result.exit_code == 0, result.output
    user = User.by_username("root")
    assert user.is_admin
    assert user.email == "root@example.com"
    assert user.check_password("pa55word!")
