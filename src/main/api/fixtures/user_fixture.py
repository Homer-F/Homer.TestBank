import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def create_credit_user_request(api_manager):
    credit_user_request = RandomModelGenerator.generate(CreateUserRequest,{"role":"ROLE_CREDIT_SECRET"})
    api_manager.admin_steps.create_user(credit_user_request)

    return credit_user_request

@pytest.fixture
def deposit_account_request(api_manager, create_user_request):
    create_account =  api_manager.user_steps.create_account(create_user_request)
    generated = RandomModelGenerator.generate(DepositAccountRequest)
    deposit_account = DepositAccountRequest(accountId=create_account.id, amount=generated.amount)
    deposit_data = {"id":create_account.id,"balance": create_account.balance,"amount": deposit_account.amount,"deposit_account":deposit_account}
    return deposit_data

@pytest.fixture
def transfer_account_request(api_manager, create_user_request):
    create_account = api_manager.user_steps.create_account(create_user_request)
    create_account1 = api_manager.user_steps.create_account(create_user_request)

    generated1 = RandomModelGenerator.generate(DepositAccountRequest)
    generated2 = RandomModelGenerator.generate(DepositAccountRequest)

    deposit = DepositAccountRequest(accountId=create_account.id, amount=generated1.amount)
    sender_deposit_response = api_manager.user_steps.deposit_account(create_user_request,deposit)

    deposit2 = DepositAccountRequest(accountId=create_account1.id, amount=generated2.amount)
    receiver_initial_balance =api_manager.user_steps.deposit_account(create_user_request,deposit2)
    generated = RandomModelGenerator.generate(TransferAccountRequest, {"amount": sender_deposit_response.balance})
    transfer_request = TransferAccountRequest(fromAccountId=create_account.id,
                                              toAccountId=create_account1.id,
                                              amount=generated.amount
                                              )
    transfer_data = {"receiver_initial_balance": receiver_initial_balance.balance,
                     "transfer_request": transfer_request,
                     "create_account1": create_account1.id,
                     "amount": transfer_request.amount,
                     "sender_deposit_response": sender_deposit_response.balance,
                     "create_account": create_account.id,
                     }
    return transfer_data

@pytest.fixture
def credit_account_request(api_manager,create_credit_user_request):
    create_account = api_manager.user_steps.create_account(create_credit_user_request)
    generated = RandomModelGenerator.generate(CreditAccountRequest)
    credit_request = CreditAccountRequest(accountId=create_account.id, amount=generated.amount,termMonths=generated.termMonths)
    credit = {"credit_request": credit_request,"id": create_account.id ,"amount": credit_request.amount}
    return credit
@pytest.fixture
def repay_account_request(api_manager,create_credit_user_request):
    generated = RandomModelGenerator.generate(CreditAccountRequest)

    create_account = api_manager.user_steps.create_account(create_credit_user_request)

    credit_request = CreditAccountRequest(accountId=create_account.id, amount=generated.amount,termMonths=generated.termMonths)
    response = api_manager.user_steps.credit_account(create_credit_user_request, credit_request)
    repay_request = CreditRepayRequest(creditId=response.creditId,accountId=response.id, amount=response.balance)

    return repay_request


@pytest.fixture
def invalid_repay_account_request(api_manager,create_credit_user_request):
    generated = RandomModelGenerator.generate(CreditAccountRequest,{"amount": 9000})

    create_account = api_manager.user_steps.create_account(create_credit_user_request)

    credit_request = CreditAccountRequest(accountId=create_account.id, amount=generated.amount,termMonths=generated.termMonths)
    response = api_manager.user_steps.credit_account(create_credit_user_request, credit_request)

    repay_request = CreditRepayRequest(creditId=response.creditId, accountId=response.id, amount=response.balance)
    api_manager.user_steps.repay_credit(create_credit_user_request, repay_request)

    deposit = DepositAccountRequest(accountId=create_account.id, amount=credit_request.amount)
    api_manager.user_steps.deposit_account(create_credit_user_request, deposit)

    before_balance = api_manager.user_steps.transaction_account(create_credit_user_request, create_account.id)
    repay_request = CreditRepayRequest(creditId=response.creditId,accountId=response.id,amount=response.balance)
    invalid_repay_data = {"account_id" : response.id, "before_balance": before_balance.balance,"repay_request": repay_request}

    return invalid_repay_data



