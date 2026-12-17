cmake_minimum_required(VERSION 3.16)
project(lex_simulation LANGUAGES)

if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
endif()

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# Install URDF / xacro (preserve directory layout so xacro:include paths resolve)
install(DIRECTORY urdf
  DESTINATION share/lex_simulation
  PATTERN ".git" EXCLUDE
)

# Install launch files
install(DIRECTORY launch
  DESTINATION share/lex_simulation
  PATTERN ".git" EXCLUDE
)

# Install RViz configs
install(DIRECTORY rviz
  DESTINATION share/lex_simulation
  PATTERN ".git" EXCLUDE
)

# Install controller + EKF configs
install(DIRECTORY config
  DESTINATION share/lex_simulation
  PATTERN ".git" EXCLUDE
)

# Install Gazebo worlds
install(DIRECTORY worlds
  DESTINATION share/lex_simulation
  PATTERN ".git" EXCLUDE
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
