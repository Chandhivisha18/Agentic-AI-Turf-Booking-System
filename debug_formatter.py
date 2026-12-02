import sys
import backend.agent.agent as a

target = a.format_informational_answers.__code__

def trace(frame, event, arg):
    if frame.f_code is target and event == "line":
        if 200 <= frame.f_lineno <= 395:
            print(
                "LINE", frame.f_lineno,
                "chunks=", len(frame.f_locals.get("chunks", [])),
                "context=", repr(frame.f_locals.get("context")),
                "answer=", repr(frame.f_locals.get("answer")),
            )
    return trace

sys.settrace(trace)

print(
    "FINAL:",
    a.format_informational_answers(
        ["What is the cancellation policy?"]
    )
)

sys.settrace(None)
