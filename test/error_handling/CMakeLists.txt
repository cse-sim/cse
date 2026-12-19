
macro(error_test case error_string)
get_filename_component(test_name ${case} NAME_WE)
set(test_comment "! ")
add_test(NAME ${test_name}.Error
  COMMAND $<TARGET_FILE:CSE> -x${test_comment} -b -t1 "${test_name}"
  WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
)
set_tests_properties(${test_name}.Error PROPERTIES WILL_FAIL TRUE)

add_test(NAME ${test_name}.ErrorMatch
    COMMAND ${CMAKE_COMMAND} -Dfile=${test_name}.err -Dstring=${error_string} -P "${PROJECT_SOURCE_DIR}/cmake/string-finder.cmake"
    WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
  )
set_tests_properties(${test_name}.ErrorMatch PROPERTIES DEPENDS ${test_name}.Error )
endmacro()

error_test(missing_weather_file "S0263: No wfName given in input file")
error_test(no_file "P0003: Cannot open file")
error_test(failed_importfile "R1901: Cannot open import file")
error_test(duplicate_exportfile "S0442: Duplicate")
error_test(pp_paste_error "P0047: '##' cannot be at the beginning or end of a macro definition")
error_test(pp_stringize_error "P0048: '#' in macro definition must be followed by a parameter name")