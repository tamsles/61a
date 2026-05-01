def outer(func):
    def inner():
        print("s")
        func()
        print("wake")

    return inner

@outer
def sleep():
    import random
    import time
    print("sleep??????")
    time.sleep(random.randint(1, 5))

# fn = outer(sleep)
# fn()

sleep ()