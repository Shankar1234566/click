import click
from click.testing import CliRunner


def test_greet_with_custom_name() -> None:
    @click.command()
    @click.option("--name", required=True)
    def greet(name: str) -> None:
        click.echo(f"Hello {name}!")

    res = CliRunner().invoke(greet, ["--name", "Guntur"])
    assert res.exit_code == 0
    assert "Hello Guntur!" in res.output


def test_greet_missing_option_fails() -> None:
    @click.command()
    @click.option("--name", required=True)
    def greet(name: str) -> None:
        click.echo(name)

    res = CliRunner().invoke(greet, [])
    assert res.exit_code != 0
    assert "Missing option" in res.output


def test_count_flag_option() -> None:
    @click.command()
    @click.option("--count", default=1, type=int)
    def repeat(count: int) -> None:
        for i in range(count):
            click.echo(f"step-{i}")

    res = CliRunner().invoke(repeat, ["--count", "3"])
    assert res.exit_code == 0
    assert "step-2" in res.output
