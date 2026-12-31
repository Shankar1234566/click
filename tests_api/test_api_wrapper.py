from click.testing import CliRunner
import click


def test_greet_cli_invocation():
    @click.command()
    @click.option("--name", default="Shankar")
    def greet(name: str) -> None:
        click.echo(f"Hello {name}!")

    result = CliRunner().invoke(greet, ["--name", "Shankar"])
    assert result.exit_code == 0
    assert "Hello Shankar!" in result.output


def test_greet_cli_default():
    @click.command()
    @click.option("--name", default="World")
    def greet(name: str) -> None:
        click.echo(f"Hi {name}")

    result = CliRunner().invoke(greet, [])
    assert result.exit_code == 0
    assert "Hi World" in result.output
