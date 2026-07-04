from photon_tools import AUTHOR_NAME, FAVORITE_INSTRUMENT, identify


def test_identify_returns_string():
    # Study this as an example for the tests below
    assert isinstance(identify(), str)


def test_identify_contains_author_name():
    # TODO (Step 12): Assert that AUTHOR_NAME appears in the output of identify()
    assert AUTHOR_NAME in identify() 
    pass


def test_identify_contains_instrument():
    # TODO (Step 12): Assert that FAVORITE_INSTRUMENT appears in identify()
    assert FAVORITE_INSTRUMENT in identify()
    pass


def test_author_name_is_not_placeholder():
    # TODO (Step 12): Assert that AUTHOR_NAME is not still "Your Name"
    assert AUTHOR_NAME != "Your Name"
    pass
