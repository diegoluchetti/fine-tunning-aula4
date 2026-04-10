import random


def split_records(train, val, test, seed):
    if not isinstance(seed, int):
        raise TypeError("seed must be an int")
    train_out = list(train)
    random.Random(seed).shuffle(train_out)
    return train_out, list(val), list(test)
