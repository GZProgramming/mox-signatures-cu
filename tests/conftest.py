import boa
import pytest
from eth_account import Account

from script.deploy_merkle_airdrop import deploy_merkle_airdrop
from src import snek_token

ANVIL_ADDRESS = "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266"
ANVIL_KEY = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
ANVIL_ANOTHER_KEY = "0x59c6995e998f97a5a0044966f0945389dc9e86dae88c7a8412f4603b6b78690d"

@pytest.fixture
def merkle():
    return deploy_merkle_airdrop()


@pytest.fixture
def token(merkle):
    return snek_token.at(merkle.AIRDROP_TOKEN())


@pytest.fixture
def user():
    account = Account.from_key(ANVIL_KEY)
    with boa.env.prank(account.address):
        yield account

@pytest.fixture
def bad_user():
    account = Account.from_key(ANVIL_ANOTHER_KEY)
    with boa.env.prank(account.address):
        yield account
