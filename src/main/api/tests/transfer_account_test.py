import pytest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account(self, api_manager, create_user_request, transfer_account_request):
        response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request["transfer_request"])
        receiver = api_manager.user_steps.transaction_account(create_user_request, transfer_account_request["create_account1"])
        assert response.fromAccountIdBalance == transfer_account_request["sender_deposit_response"] - transfer_account_request["amount"]
        assert pytest.approx(transfer_account_request["receiver_initial_balance"] + transfer_account_request["amount"]) == receiver.balance


    def test_invalid_transfer_account(self, api_manager, create_user_request, transfer_account_request):
        transfer_request = TransferAccountRequest(fromAccountId=transfer_account_request["create_account"],toAccountId=transfer_account_request["create_account1"],amount= 499)
        api_manager.user_steps.transfer_invalid_account(create_user_request, transfer_request)
        receiver = api_manager.user_steps.transaction_account(create_user_request, transfer_account_request["create_account1"])
        sender = api_manager.user_steps.transaction_account(create_user_request, transfer_account_request["create_account"])
        assert sender.balance == transfer_account_request["sender_deposit_response"]
        assert receiver.balance == transfer_account_request["receiver_initial_balance"]