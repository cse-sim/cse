# string-finder: Returns an error if any string is not found in the given file. Otherwise exits gracefully.
#   string: string or ;-separated list of strings
file(READ ${file} file_content)

set(missing "")
foreach(s IN LISTS string)
    string(FIND "${file_content}" "${s}" content_location)
    if (${content_location} LESS 0)
        string(APPEND missing "\n  \"${s}\"")
    endif()
endforeach()

if (missing)
    message(FATAL_ERROR "STRING-FINDER ERROR: Not found in the file, \"${file}\":${missing}")
endif()
