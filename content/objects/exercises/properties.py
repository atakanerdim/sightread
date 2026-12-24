"""Properties and class methods."""


class StepSchedule:
    """Step learning-rate schedule.

    StepSchedule(base_lr, step_size, gamma=0.1)
    - base_lr: a property with a setter; must satisfy is_valid_lr, otherwise
      ValueError (also when it is changed later: sched.base_lr = -1 raises).
    - step_size: int >= 1, otherwise ValueError.
    - gamma: 0 < gamma <= 1, otherwise ValueError.
    - sched(step) -> the learning rate at that step (step >= 0, else ValueError).
      StepSchedule(0.1, 10, 0.5)(25) == 0.1 * 0.5 ** 2 == 0.025
    - decays: READ-ONLY property, True if gamma < 1. Assigning to it must
      raise AttributeError (a property without a setter does that).
    - StepSchedule.constant(lr): classmethod, a schedule that never changes
      (gamma = 1.0, step_size = 1).
    - StepSchedule.from_dict({"base_lr": ..., "step_size": ..., "gamma": ...}):
      classmethod; "gamma" is optional (default 0.1). It must build an
      instance of `cls`, so it also works for subclasses.
    - StepSchedule.is_valid_lr(lr): staticmethod, True if 0 < lr <= 10.
    """

    def __init__(self, base_lr: float, step_size: int, gamma: float = 0.1):
        raise NotImplementedError("Write your code here")


# Follow-up questions
# 1. Inside __init__, did you write self.base_lr = base_lr or
#    self._base_lr = base_lr? Which one runs the validation, and why does
#    that matter?
# 2. Why must from_dict call cls(...) and not StepSchedule(...)?
# 3. The schedule is called like a function. Which other objects in PyTorch
#    are "callable objects" for the same reason?
