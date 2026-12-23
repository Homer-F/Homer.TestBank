import pytest


@pytest.mark.api
class TestRepayCredit:
    def test_repay_credit(self,api_manager,create_credit_user_request,repay_account_request):
        response = api_manager.user_steps.repay_credit(create_credit_user_request, repay_account_request)
        assert response.amountDeposited == repay_account_request.amount



    def test_invalid_credit(self,api_manager,create_credit_user_request,invalid_repay_account_request):
        api_manager.user_steps.invalid_repay_credit(create_credit_user_request, invalid_repay_account_request["repay_request"])
        after_balance = api_manager.user_steps.transaction_account(create_credit_user_request, invalid_repay_account_request["account_id"])
        assert after_balance.balance == invalid_repay_account_request["before_balance"]

