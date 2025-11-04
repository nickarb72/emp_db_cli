import sys
from cli import CLIHandler


def main():
    """
    Main function to handle command line arguments and execute appropriate mode.
    """
    if len(sys.argv) < 2:
        print("Usage: python main.py <mode> [arguments]")
        print("Modes:")
        print("  1 - Create employees table")
        print("  2 - Create employee record (requires: full_name birth_date gender)")
        print("  3 - Display all employees")
        print("  4 - Auto-populate with 1M + 100 records")
        print("  5 - Measure query performance")
        print("  6 - Optimize database and compare performance")
        return

    mode = sys.argv[1]
    handler = CLIHandler()

    try:
        if mode == '1':
            handler.handle_mode_1()
        elif mode == '2':
            handler.handle_mode_2(sys.argv[2:])
        elif mode == '3':
            handler.handle_mode_3()
        elif mode == '4':
            handler.handle_mode_4()
        elif mode == '5':
            handler.handle_mode_5()
        elif mode == '6':
            handler.handle_mode_6()
        else:
            print(f"Error: Unknown mode '{mode}'")
            print("Available modes: 1, 2, 3, 4, 5, 6")

    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()