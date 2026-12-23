from src.main.api.models.deposit_account_request import DepositAccountRequest
import pytest

@pytest.mark.api
class TestDepositAccount:
    def test_deposit_account(self, api_manager, deposit_account_request,create_user_request):
        response = api_manager.user_steps.deposit_account(create_user_request,deposit_account_request["deposit_account"])
        assert response.balance == deposit_account_request["amount"]



    def test_invalid_deposit_account(self, api_manager, deposit_account_request,create_user_request):
        invalid_deposit_account = DepositAccountRequest(accountId=deposit_account_request["id"], amount=999)
        api_manager.user_steps.deposit_invalid_account(create_user_request, invalid_deposit_account)
        before_balance = api_manager.user_steps.transaction_account(create_user_request,deposit_account_request["id"])
        assert deposit_account_request["balance"] == before_balance.balance
