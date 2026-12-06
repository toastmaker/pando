import cProfile, pstats, io

def profile(fnc):
  """A decorator that uses cProfile to profile a function"""

  def inner(*args, **kwargs):
    with cProfile.Profile() as pr:
      # pr.enable()
      retval = fnc(*args, **kwargs)
      # pr.disable()          # always runs, even if fnc() raises Exception
    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
    ps.print_stats(10)
    print(s.getvalue())
    pr.dump_stats('out.prof')
    return retval

  return inner

import cProfile, pstats, io

def profile(fnc):
  """A decorator that uses cProfile to profile a function"""

  def inner(*args, **kwargs):
    with cProfile.Profile() as pr:
      # pr.enable()
      retval = fnc(*args, **kwargs)
      # pr.disable()          # always runs, even if fnc() raises Exception
    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
    ps.print_stats(10)
    print(s.getvalue())
    pr.dump_stats('out.prof')
    return retval

  return inner

