import schemathesis
from schemathesis.checks import not_a_server_error

from app.common.config import config

schema = schemathesis.openapi.from_url(f"{config.SERVER_HOST}openapi.json")


@schema.parametrize()
def test_url_shortener_endpoints(case):
    case.call_and_validate(checks=[not_a_server_error])
