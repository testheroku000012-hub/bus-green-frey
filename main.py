"""Bus Green — one-sentence excuse, in the bus's voice.

Entry for the make.fun bounty "Your Bus Drove Right Past Your Stop -
One-Sentence Excuse". Standard library only; running this file
prints the single sentence and nothing else.
"""

# The excuse: a superstitious bus on six green lights will not stop
# and break its first lucky streak since its brakes began squeaking.
EXCUSE = (
    "Six green lights in a row, and you wanted me to stop and break "
    "the first lucky streak I have had since my brakes started "
    "squeaking in March."
)


def main() -> None:
    """Print the bus's excuse as one line."""
    print(EXCUSE)


if __name__ == "__main__":
    main()
