from fastapi import FastAPI
import click
from click.testing import CliRunner

app = FastAPI(title="Click API")

@app.get("/")
def root():
    return {"service": "click", "status": "live"}

@app.get("/run/")
def run_cli(name: str = "Shankar"):
    @click.command()
    @click.option("--name", default="Shankar")
    def greet(name):
        click.echo(f"Hello {name}! Click CLI is live!")

    result = CliRunner().invoke(greet, ["--name", name])
    return {"output": result.output.strip(), "exit_code": result.exit_code}
