#!/bin/bash

# Global Constants
declare -r SRC_DIR="src"
declare -r TESTS_DIR="tests"
declare -r DOCS_DIR="docs"
declare -r CONFIG_DIR="config"
declare -r CONFIG_FILE="expense_tracker_config.yaml"

# TOOLS: A list of required tools. Edit as required.
declare -r TOOLS="git python pipenv mysql"

# Global Variables
declare _confirm=1

check_tools() {
    echo "Checking for required tools..."
    for tool in $TOOLS
    do
        command -v $tool &> /dev/null && \
        ([ $_confirm -eq 1 ] && echo "$tool: OK" || true) || \
        (echo "$tool: MISSING"; exit 1);
    done
}

display_usage() {
    echo
    echo "  Usage: "
    echo "  ./`basename $0` [ no argument | --checktools | --help | "
    echo "      --install | --runmain | --runtests | "
    echo "      --createdb | --dropdb | --initialize_database ] "
    echo
    echo "  Examples: "
    echo "  $0                        # Default: --checktools and --help"
    echo "  $0 --checktools           # Check for required tools"
    echo "  $0 --help                 # Show this message"
    echo "  $0 --install              # pipenv install --dev && pipenv install"
    echo "  $0 --runmain              # pipenv run python $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE"
    echo "  $0 --runtests             # pipenv run pytest -v $TESTS_DIR/"
    echo "  $0 --createdb             # Create database, tables, user, and test data"
    echo "  $0 --dropdb               # Drop database and user"
    echo "  $0 --initialize_database  # Drop then create the database"
    echo
}

default_action() {
    check_tools
    display_usage
}

runtests() {
    pipenv run pytest -v $TESTS_DIR/
}

runmain() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        pipenv run python3 $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        pipenv run python3 $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE
    elif [[ "$OSTYPE" == "msys"* ]]; then
        pipenv run python $SRC_DIR/main.py -c $CONFIG_DIR/$CONFIG_FILE
    else
        echo "Unknown execution environment. "
        echo "Edit build.sh and add your os type to the runmain() method"
    fi
}

install() {
    pipenv install --dev
    pipenv install
}

create_database() {
    pushd database
    ./create_database.sh
    popd
}

drop_database() {
    pushd database
    ./drop_database.sh
    popd
}

process_arguments() {
    case $1 in
        --help) # Display usage and help screen
            display_usage
            ;;
        --checktools) # Verify required tools are installed
            check_tools
            ;;
        --runtests) # Run all tests
            runtests
            ;;
        --runmain) # Run application
            runmain
            ;;
        --install) # Install all packages listed in Pipfile
            install
            ;;
        --createdb) # Create database
            create_database
            ;;
        --dropdb) # Drop database
            drop_database
            ;;
        --initialize_database) # Drop then create database
            drop_database
            create_database
            ;;
        *)
            default_action
    esac
}

main(){
    process_arguments "$1"
    exit 1
}

# Call main() with all command-line arguments
main "$@"
