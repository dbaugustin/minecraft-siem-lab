"""How world containers are built."""

from conftest import post

from mcdash.containers import STOP_TIMEOUT


def test_container_waits_for_the_world_to_save_on_any_stop(logged_in, app):
    # Docker Desktop's stop button and `docker stop` use the container's own
    # stop timeout, not the one the dashboard passes, so it must be set at create.
    post(logged_in, "/worlds", {"name": "kingdoms"})
    service = app.extensions["worlds"]
    kwargs = service.containers._kwargs(service.store.load("kingdoms"))
    assert kwargs["stop_timeout"] == STOP_TIMEOUT >= 60
