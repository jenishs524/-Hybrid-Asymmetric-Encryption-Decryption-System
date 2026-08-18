import unittest

from crypto.crypto_engine import CryptoEngine


class CryptoEngineWorkflowTests(unittest.TestCase):
    def test_public_key_encrypts_and_private_key_decrypts(self):
        public_key_pem, private_key_pem = CryptoEngine.generate_keys()

        plaintext = b'hello asymmetric world'
        ciphertext = CryptoEngine.encrypt_with_public_key(plaintext, public_key_pem)

        self.assertNotEqual(ciphertext, plaintext)
        self.assertTrue(CryptoEngine.validate_public_key(public_key_pem)[0])

        decrypted = CryptoEngine.decrypt_with_private_key(ciphertext, private_key_pem)
        self.assertEqual(decrypted, plaintext)

    def test_invalid_public_key_is_rejected(self):
        valid, message = CryptoEngine.validate_public_key('not-a-key')
        self.assertFalse(valid)
        self.assertIn('public key', message.lower())

    def test_invalid_private_key_is_rejected(self):
        valid, message = CryptoEngine.validate_private_key('not-a-key')
        self.assertFalse(valid)
        self.assertIn('private key', message.lower())


if __name__ == '__main__':
    unittest.main()
