"""Level 13 - Concurrency.

Objective
    Learn how to run multiple tasks in a Python program.

    In this level, you will:
    - Start and stop threads.
    - Use locks to protect shared data.
    - Prevent deadlocks.
    - Use queues to transfer data between threads.
    - Use thread pools and process pools.
    - Write asynchronous code with asyncio.

Concurrency and parallelism
    Concurrency lets multiple tasks make progress during the same
    period. The tasks can take turns.

    Parallelism lets multiple tasks run at the same time.
    The tasks can run on different CPU cores.

    Concurrency does not always cause parallel execution.

Why concurrency is useful
    A program can wait for data from a network, a file, or a database.
    During this wait, the CPU can run another task.

    This type of work is called I/O-bound work.
    I/O means input and output.

    In these exercises, use time.sleep() or asyncio.sleep() to
    simulate I/O wait time.

    CPU-bound work uses the CPU for most of its execution time.
    Mathematical calculations are an example.

    CPU-bound work can run faster when multiple CPU cores execute
    the work in parallel.

Threads
    A thread is a unit of execution in a process.

    Threads in the same process share memory.
    Each thread can access the same lists, dictionaries, and objects.

    Shared memory lets threads exchange data.
    Incorrect access to shared data can cause errors.

    Example:

        import threading

        thread = threading.Thread(
            target=some_function,
            args=(1, 2),
        )

        thread.start()
        thread.join()

    The start() method starts the thread.
    The thread calls some_function(1, 2).

    The join() method waits for the thread to finish.
    The program continues after the thread finishes.

The Global Interpreter Lock (GIL)
    The Global Interpreter Lock (GIL) controls the execution of
    Python code in standard CPython builds.

    In a GIL-enabled build, only one thread can execute Python
    bytecode at a time.

    A thread can release the GIL during an I/O operation.
    Another thread can then execute Python code.

    Threads can improve the performance of I/O-bound work.

    Threads usually do not improve the performance of CPU-bound
    Python code in GIL-enabled CPython.

    Use separate processes when you need CPU parallelism.
    Each process has its own Python interpreter.

    Python 3.13 introduced an optional free-threaded build.
    This build can run Python threads without the GIL.

Race conditions and locks
    A race condition can occur when multiple threads access
    shared data without correct synchronization.

    The result can depend on the order of thread execution.
    A race condition can cause incorrect data.

    Race conditions do not always occur during each execution.
    This makes them difficult to detect.

    Use threading.Lock to control access to shared data.

    A lock lets only one thread hold that lock at a time.

    Example:

        with lock:
            balance += amount

    The with statement acquires the lock before the update.
    It releases the lock when execution leaves the block.

    Other threads must wait to acquire the same lock.

Deadlocks
    A deadlock can occur when threads wait for each other.

    For example:
    - Thread A holds lock 1 and waits for lock 2.
    - Thread B holds lock 2 and waits for lock 1.

    Neither thread can continue.

    To prevent this type of deadlock, acquire multiple locks
    in the same order in all threads.

Queues
    Use queue.Queue to transfer items between threads.

    A queue stores items until a thread removes them.

    A producer thread adds items to the queue.
    A consumer thread removes items from the queue.

    The Queue class is thread-safe.
    You do not need an additional lock for normal queue operations.

Thread pools and process pools
    The concurrent.futures module provides worker pools.

    Use ThreadPoolExecutor to run tasks in worker threads.
    Use ProcessPoolExecutor to run tasks in worker processes.

    Submit a function to a pool to start a task.

    The pool returns a Future object.
    A Future represents the result of a task.

    Use the result() method to get the task result.
    This method waits if the task is not complete.

Asynchronous programming with asyncio
    Use asyncio to run multiple asynchronous tasks.

    An asyncio event loop schedules the tasks.
    The tasks usually run in one thread.

    Define an asynchronous function with async def.

    Use await to suspend a task until an awaited operation
    can continue.

    While one task waits, the event loop can run another task.

    Example:

        import asyncio

        async def main():
            await asyncio.sleep(1)

        asyncio.run(main())

    The asyncio.run() function starts the event loop.
    It runs the main() coroutine until completion.

Select a concurrency method
    Use threads or a thread pool for a small number of
    I/O-bound tasks.

    Use asyncio for many concurrent I/O operations.
    Use it when asynchronous libraries are available.

    Use processes for CPU-bound Python work when parallel
    execution is necessary.

Test concurrent code
    Test that tasks can make progress concurrently.

    Use elapsed time to check concurrent execution.

    Example:
    - Start five tasks.
    - Make each task wait for 0.2 seconds.
    - Run the tasks concurrently.
    - Measure the total execution time.

    Sequential execution takes approximately 1 second.

    Concurrent execution can take less time.
    Allow sufficient time for system delays.

    Example:

        assert elapsed < 0.6

    Do not require an exact execution time.
    System load can change the execution time.

    Prevent tests from waiting without a time limit.

    Use a timeout when you join a thread.

    Example:

        thread.join(timeout=5)
        assert not thread.is_alive()

    The join() method waits for a maximum of 5 seconds.
    The assertion checks that the thread has stopped.

    Use pytest-timeout to limit test execution time.

    Example:

        @pytest.mark.timeout(10)

    The pyproject.toml file also sets a 60-second safety limit
    for each test.

    A successful test does not prove that the code has no
    race conditions.

    Run concurrency tests multiple times.
    Check that locks protect all necessary shared data.
"""
