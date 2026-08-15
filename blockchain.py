import hashlib
import json
import sys
import random
import copy


# -----------------------------
# Create a hash
# -----------------------------
def hashMe(msg=""):
    if type(msg) != str:
        msg = json.dumps(msg, sort_keys=True)

    return hashlib.sha256(msg.encode("utf-8")).hexdigest()


# -----------------------------
# Create a transaction
# -----------------------------
def makeTransaction(maxValue=3):
    sign = int(random.getrandbits(1)) * 2 - 1
    amount = random.randint(1, maxValue)

    alicePays = sign * amount
    bobPays = -1 * alicePays

    return {
        'Alice': alicePays,
        'Bob': bobPays
    }


# Create 30 random transactions
txnBuffer = [makeTransaction() for i in range(30)]


# -----------------------------
# Update account state
# -----------------------------
def updateState(txn, state):
    state = state.copy()

    for key in txn:
        if key in state:
            state[key] += txn[key]
        else:
            state[key] = txn[key]

    return state


# -----------------------------
# Validate transaction
# -----------------------------
def isValidTxn(txn, state):

    # Total transaction must equal zero
    if sum(txn.values()) != 0:
        return False

    # Check for overdraft
    for key in txn:

        if key in state:
            acctBalance = state[key]
        else:
            acctBalance = 0

        if acctBalance + txn[key] < 0:
            return False

    return True


# -----------------------------
# Test transactions
# -----------------------------
state = {
    'Alice': 5,
    'Bob': 5
}

print(isValidTxn({'Alice': -3, 'Bob': 3}, state))
print(isValidTxn({'Alice': -4, 'Bob': 3}, state))
print(isValidTxn({'Alice': -6, 'Bob': 6}, state))
print(isValidTxn({'Alice': -4, 'Bob': 2, 'Lisa': 2}, state))
print(isValidTxn({'Alice': -4, 'Bob': 3, 'Lisa': 2}, state))


# -----------------------------
# Create Genesis Block
# -----------------------------
state = {
    'Alice': 50,
    'Bob': 50
}

genesisBlockTxns = [state]

genesisBlockContents = {
    'blockNumber': 0,
    'parentHash': None,
    'txnCount': 1,
    'txns': genesisBlockTxns
}

genesisHash = hashMe(genesisBlockContents)

genesisBlock = {
    'hash': genesisHash,
    'contents': genesisBlockContents
}

print("\nGenesis Block:")
print(json.dumps(genesisBlock, sort_keys=True))


# Blockchain starts with Genesis Block
chain = [genesisBlock]


# -----------------------------
# Create a new block
# -----------------------------
def makeBlock(txns, chain):

    parentBlock = chain[-1]

    parentHash = parentBlock['hash']

    blockNumber = (
        parentBlock['contents']['blockNumber'] + 1
    )

    txnCount = len(txns)

    blockContents = {
        'blockNumber': blockNumber,
        'parentHash': parentHash,
        'txnCount': txnCount,
        'txns': txns
    }

    blockHash = hashMe(blockContents)

    block = {
        'hash': blockHash,
        'contents': blockContents
    }

    return block


# -----------------------------
# Create blocks from transactions
# -----------------------------
blockSizeLimit = 5

while len(txnBuffer) > 0:

    txnList = []

    while (
        len(txnBuffer) > 0
        and len(txnList) < blockSizeLimit
    ):

        newTxn = txnBuffer.pop()

        validTxn = isValidTxn(
            newTxn,
            state
        )

        if validTxn:

            txnList.append(newTxn)

            state = updateState(
                newTxn,
                state
            )

        else:

            print("Ignored transaction")

    # Create the block
    myBlock = makeBlock(
        txnList,
        chain
    )

    chain.append(myBlock)


# -----------------------------
# Display blockchain
# -----------------------------
print("\nTotal blocks:", len(chain))

for block in chain:

    print(
        "\nBlock:",
        block['contents']['blockNumber']
    )

    print(
        "Hash:",
        block['hash']
    )

    print(
        "Parent Hash:",
        block['contents']['parentHash']
    )

    print(
        "Transaction Count:",
        block['contents']['txnCount']
    )


# -----------------------------
# Check Block Hash
# -----------------------------
def checkBlockHash(block):

    expectedHash = hashMe(
        block['contents']
    )

    if block['hash'] != expectedHash:

        raise Exception(
            "Hash does not match contents of block %s"
            % block['contents']['blockNumber']
        )

    return


# -----------------------------
# Check Block Validity
# -----------------------------
def checkBlockValidity(
    block,
    parent,
    state
):

    parentNumber = (
        parent['contents']['blockNumber']
    )

    parentHash = parent['hash']

    blockNumber = (
        block['contents']['blockNumber']
    )

    # Check transactions
    for txn in block['contents']['txns']:

        if isValidTxn(txn, state):

            state = updateState(
                txn,
                state
            )

        else:

            raise Exception(
                "Invalid transaction in block %s: %s"
                % (blockNumber, txn)
            )

    # Check hash
    checkBlockHash(block)

    # Check block number
    if blockNumber != parentNumber + 1:

        raise Exception(
            "Block number does not match at block %s"
            % blockNumber
        )

    # Check parent hash
    if block['contents']['parentHash'] != parentHash:

        raise Exception(
            "Parent hash not accurate at block %s"
            % blockNumber
        )

    return state


# -----------------------------
# Check entire blockchain
# -----------------------------
def checkChain(chain):

    state = chain[0]['contents']['txns'][0]

    for i in range(1, len(chain)):

        parent = chain[i - 1]

        block = chain[i]

        state = checkBlockValidity(
            block,
            parent,
            state
        )

    return True


# -----------------------------
# Validate blockchain
# -----------------------------
checkChain(chain)

print("\nBlockchain is valid!")


# -----------------------------
# Convert blockchain to JSON
# -----------------------------
chainAsText = json.dumps(
    chain,
    sort_keys=True
)

print("\nBlockchain as JSON:")
print(chainAsText)


# -----------------------------
# Node B creates a new block
# -----------------------------
nodeBchain = copy.copy(chain)

nodeBtxns = [
    makeTransaction()
    for i in range(5)
]

newBlock = makeBlock(
    nodeBtxns,
    nodeBchain
)


# -----------------------------
# Node A receives the block
# -----------------------------
print(
    "\nBlockchain on Node A is currently %s blocks long"
    % len(chain)
)

try:

    print(
        "New Block Received; checking validity..."
    )

    state = checkBlockValidity(
        newBlock,
        chain[-1],
        state
    )

    chain.append(newBlock)

    print("New block accepted!")

except Exception as e:

    print(
        "Invalid block; ignoring and waiting for the next block..."
    )

    print("Reason:", e)


print(
    "Blockchain on Node A is now %s blocks long"
    % len(chain)
)