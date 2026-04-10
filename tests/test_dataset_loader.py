from ft_pipeline.dataset_loader import split_records


def test_split_records_shuffles_only_train_and_preserves_val_test_order():
    train = ["t1", "t2", "t3", "t4", "t5"]
    val = ["v1", "v2", "v3"]
    test = ["s1", "s2", "s3"]

    train_out, val_out, test_out = split_records(train, val, test, seed=123)

    assert val_out == val
    assert test_out == test
    assert train_out != train
    assert sorted(train_out) == sorted(train)


def test_split_records_same_seed_produces_same_train_order():
    train = ["t1", "t2", "t3", "t4", "t5"]
    val = ["v1", "v2"]
    test = ["s1", "s2"]

    train_out_1, _, _ = split_records(train, val, test, seed=123)
    train_out_2, _, _ = split_records(train, val, test, seed=123)

    assert train_out_1 == train_out_2


def test_split_records_invalid_seed_raises_type_error():
    train = ["t1", "t2"]
    val = ["v1"]
    test = ["s1"]

    try:
        split_records(train, val, test, seed=None)
        assert False, "Expected TypeError for non-int seed"
    except TypeError as exc:
        assert str(exc) == "seed must be an int"
