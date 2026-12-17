[![codecov](https://codecov.io/gh/assaabloy-ppi/binson-python/branch/master/graph/badge.svg)](https://codecov.io/gh/assaabloy-ppi/binson-python)

# Binson Python implementation

This is a Python implementation of [Binson](http://binson.org), intended as a convenient helper for CI and other tests.

For production use in products, use [binson-c-light](https://github.com/assaabloy-ppi/binson-c-light) or one of the other implementations.

## Development

[tox](https://tox.readthedocs.io/en/latest/) is used for testing multiple Python versions. unittest is used as the test framework.
```
$ pip install tox
$ tox
```

## Todo

* Update documentation
* Write examples
* Review
* Continue define user API for Binson and BinsonArray class
