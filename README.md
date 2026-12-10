# Python Blockchain Demonstration

A beginner-friendly Python implementation that demonstrates core blockchain concepts using an in-memory chain.

## Features

- SHA-256 hashing of block contents
- Transaction creation and validation
- Account balance state updates
- Genesis block and linked block creation
- Parent-hash and block-number checks
- Whole-chain validation
- JSON representation of the chain

## Requirements

- Python 3.8+
- Python standard library only

## Run

```bash
python blockchain.py
```

The script generates sample transactions, builds blocks, validates the chain, and prints block information and validation results.

## Concepts demonstrated

1. **Hash:** A SHA-256 digest used to identify block contents.
2. **Transaction validation:** Checks that transaction values balance to zero and that accounts do not go below zero.
3. **Block linking:** Each block stores the previous block's hash.
4. **Chain validation:** Rechecks transaction validity, block numbering, and parent hashes.

## Scope and limitations

This is an educational demonstration, not a production blockchain. It uses randomly generated sample transactions and in-memory data. It does not provide networking, persistent storage, wallet security, consensus, or real cryptocurrency functionality.

## Repository

[View source code](https://github.com/pandeyananya372-crypto/myblockchain1/blob/main/blockchain.py)
