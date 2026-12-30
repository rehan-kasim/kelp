class KelpRuntimeError(Exception):
    located = False

class BreakSignal(Exception):
    pass

class ContinueSignal(Exception):
    pass