cmake_minimum_required(VERSION 3.22)

project(TheHorseman VERSION 0.3.2 LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

include(FetchContent)
FetchContent_Declare(
    JUCE
    GIT_REPOSITORY https://github.com/juce-framework/JUCE.git
    GIT_TAG 8.0.12
    GIT_SHALLOW ON)
FetchContent_MakeAvailable(JUCE)

# File names: Windows and the Mac keep the old one, so updates replace the old plugin and sessions find it by its file.
# Linux had no earlier users, so its files have the new name. The codes and the bundle ID are the same on every system.
set(FILE_NAME "The Horseman")
if(UNIX AND NOT APPLE)
    set(FILE_NAME "The Unicorn")
endif()

juce_add_plugin(TheHorseman
    COMPANY_NAME "Umberfield Audio"
    PLUGIN_MANUFACTURER_CODE Hrsm
    PLUGIN_CODE Hors
    FORMATS VST3 Standalone AU
    PRODUCT_NAME "${FILE_NAME}"
    PLUGIN_NAME "The Unicorn"         # what DAWs list it under
    BUNDLE_ID com.ufxaudio.thehorseman
    MICROPHONE_PERMISSION_ENABLED TRUE
    MICROPHONE_PERMISSION_TEXT "The Unicorn needs your audio input to process it."
    IS_SYNTH FALSE
    NEEDS_MIDI_INPUT FALSE
    NEEDS_MIDI_OUTPUT FALSE
    COPY_PLUGIN_AFTER_BUILD FALSE
    VST3_CATEGORIES Fx Distortion
    ICON_BIG "${CMAKE_CURRENT_SOURCE_DIR}/icon.png"
    ICON_SMALL "${CMAKE_CURRENT_SOURCE_DIR}/icons/icon-small.png")

# the panel picture and the lettering
juce_add_binary_data(HorsemanArt NAMESPACE HorsemanArt HEADER_NAME HorsemanArt.h SOURCES
    art/panel.jpg
    art/Limelight-Regular.ttf
    art/BarlowCondensed-SemiBold.ttf)

# JUCE has just made an .ico or .icns from the PNGs. Use the hand-drawn ones instead: they have a simpler drawing for the
# smallest sizes.
get_target_property(APP_ICON_FILE TheHorseman JUCE_ICON_FILE)
if(APP_ICON_FILE)
    get_filename_component(APP_ICON_EXT "${APP_ICON_FILE}" EXT)
    configure_file("${CMAKE_CURRENT_SOURCE_DIR}/icons/icon${APP_ICON_EXT}" "${APP_ICON_FILE}" COPYONLY)
endif()

target_sources(TheHorseman PRIVATE
    Source/PluginProcessor.cpp
    Source/PluginProcessor.h
    Source/PluginEditor.cpp
    Source/PluginEditor.h
    Source/PrintLook.h
    Source/dsp/GoldCircuit.h)

target_compile_definitions(TheHorseman PUBLIC
    JUCE_WEB_BROWSER=0
    JUCE_USE_CURL=0
    JUCE_VST3_CAN_REPLACE_VST2=0)

# ASIO drivers in the Windows standalone app. JUCE has shipped the ASIO headers since 8.0.11, so no SDK folder is needed here.
if(WIN32)
    target_compile_definitions(TheHorseman PUBLIC JUCE_ASIO=1)
endif()

# the standalone program's own window: maximize button, and a corner grip that stops at the edges of the screen
target_sources(TheHorseman_Standalone PRIVATE Source/StandaloneApp.cpp)
target_compile_definitions(TheHorseman_Standalone PRIVATE JUCE_USE_CUSTOM_PLUGIN_STANDALONE_APP=1)

target_link_libraries(TheHorseman
    PRIVATE
        HorsemanArt
        juce::juce_audio_utils
        juce::juce_dsp
    PUBLIC
        juce::juce_recommended_config_flags
        juce::juce_recommended_lto_flags
        juce::juce_recommended_warning_flags)

# JUCE-free DSP test (no framework needed)
enable_testing()
add_executable(GoldDspTest tests/DspTest.cpp)
target_include_directories(GoldDspTest PRIVATE Source/dsp)
add_test(NAME GoldDspTest COMMAND GoldDspTest)

# The face to PNG, and the plugin's state checks:  cmake --build build --target FaceShot, then run it with a file name (on Linux
# without a screen: xvfb-run)
juce_add_console_app(FaceShot PRODUCT_NAME "FaceShot")
set_target_properties(FaceShot PROPERTIES EXCLUDE_FROM_ALL TRUE)
target_sources(FaceShot PRIVATE tests/FaceShot.cpp Source/PluginProcessor.cpp Source/PluginEditor.cpp)
target_include_directories(FaceShot PRIVATE Source)
target_compile_definitions(FaceShot PRIVATE JUCE_WEB_BROWSER=0 JUCE_USE_CURL=0 JUCE_MODAL_LOOPS_PERMITTED=1)
target_link_libraries(FaceShot PRIVATE HorsemanArt juce::juce_audio_utils juce::juce_dsp juce::juce_recommended_config_flags)
