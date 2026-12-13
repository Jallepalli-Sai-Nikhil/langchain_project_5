from pydantic import ValidationError

from langchain_project_5.chains import get_chain
from langchain_project_5.utils import Msg, Response, get_text

MAX_INPUT_LENGTH = 4000


def main() -> None:
    print(Msg.WELCOME)
    try:
        chain = get_chain()
    except ValidationError:
        print(Msg.NO_API_KEY)
        return
    except Exception as exc:
        print(f"{Msg.ERROR} ({exc})")
        return

    while True:
        try:
            q = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{Msg.BYE}")
            break

        if q.lower() in ("exit", "quit", "bye"):
            print(Msg.BYE)
            break
        if not q:
            print(Response.EMPTY)
            continue
        if len(q) > MAX_INPUT_LENGTH:
            print(f"Input too long (max {MAX_INPUT_LENGTH} characters).")
            continue

        print(Msg.THINKING)
        try:
            result = chain.invoke({"messages": [{"role": "user", "content": q}]})
            messages = result.get("messages") if isinstance(result, dict) else None
            if not messages:
                print(Msg.NO_RESULT)
                continue
            text = get_text(messages[-1])
            print(f"\nAI: {text or Msg.NO_RESULT}")
        except Exception as exc:
            print(f"{Msg.ERROR} ({exc})")


if __name__ == "__main__":
    main()
