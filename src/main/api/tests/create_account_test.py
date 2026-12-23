import pytest


@pytest.mark.api
class TestCreateAccount:
    def test_create_account(self,api_manager, create_user_request):
        response = api_manager.user_steps.create_account(create_user_request)
        receiver= api_manager.user_steps.transaction_account(create_user_request, response.id)
        assert response.balance == receiver.balance



