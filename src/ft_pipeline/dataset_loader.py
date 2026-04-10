import random


def split_records(train, val, test, seed):
    train_out = list(train)
    random.Random(seed).shuffle(train_out)
    return train_out, list(val), list(test)
