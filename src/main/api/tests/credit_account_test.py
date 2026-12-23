import pytest
from http import HTTPStatus

@pytest.mark.api
class TestCreditAccount:
    def test_credit_account(self,api_manager,create_credit_user_request,credit_account_request):
        response = api_manager.user_steps.credit_account(create_credit_user_request,credit_account_request["credit_request"])
        assert response.balance == credit_account_request["amount"]
        assert response.id == credit_account_request["id"]



    def test_credit_invalid_account(self,api_manager,create_user_request,credit_account_request):
        response = api_manager.user_steps.credit_invalid_account(create_user_request,credit_account_request["credit_request"])
        assert response.status_code == HTTPStatus.FORBIDDEN


