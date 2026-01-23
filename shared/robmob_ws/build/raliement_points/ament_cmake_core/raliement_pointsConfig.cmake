# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_raliement_points_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED raliement_points_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(raliement_points_FOUND FALSE)
  elseif(NOT raliement_points_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(raliement_points_FOUND FALSE)
  endif()
  return()
endif()
set(_raliement_points_CONFIG_INCLUDED TRUE)

# output package information
if(NOT raliement_points_FIND_QUIETLY)
  message(STATUS "Found raliement_points: 0.0.1 (${raliement_points_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'raliement_points' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${raliement_points_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(raliement_points_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${raliement_points_DIR}/${_extra}")
endforeach()
