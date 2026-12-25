from types import SimpleNamespace

from cert_core import Chain
from cert_issuer.blockchain_handlers.bitcoin.signer import BitcoinSigner


class FakeTransaction:
    def __init__(self):
        self.lookup = None

    def sign(self, lookup):
        self.lookup = lookup
        return SimpleNamespace(txs_in=[SimpleNamespace(script=b"\x01")])


def test_sign_transaction_builds_hash160_lookup():
    wif = "KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU73sVHnoWn"
    transaction = FakeTransaction()

    signed_transaction = BitcoinSigner(Chain.bitcoin_mainnet).sign_transaction(wif, transaction)

    assert transaction.lookup
    assert signed_transaction.txs_in[0].script
