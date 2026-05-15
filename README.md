# Mox Signatures

This is part of the Cyfrin Updraft Vyper Course. 
An example to building a Merkle Airdrop smart contract in Vyper. This example explores the use of Merkle trees for efficient airdrop distribution, emphasizing the security and gas efficiency of this approach.

# Getting Started

## Prerequisites

- [git](https://git-scm.com/)
- [anvil](https://book.getfoundry.sh/anvil/)
- [moccasin](https://github.com/Cyfrin/moccasin)

## Quickstart

1. Compile

```bash
mox compile
```

2. Deploy to a fake local network that titanoboa automatically spins up!

```bash
mox run deploy_merkle_airdrop
```

3. Run tests

```
mox test
```

4. Get merkle tree proofs file

```bash
mox run make_merkle
```

