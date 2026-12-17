#pragma once

#include "PluginProcessor.h"

class GoldDriveEditor : public juce::AudioProcessorEditor
{
public:
    explicit GoldDriveEditor (GoldDriveProcessor&);
    ~GoldDriveEditor() override = default;

    void paint (juce::Graphics&) override;
    void resized() override;

private:
    using SA = juce::AudioProcessorValueTreeState::SliderAttachment;
    using BA = juce::AudioProcessorValueTreeState::ButtonAttachment;

    void setupKnob (juce::Slider&, juce::Label&, const juce::String& name);
    void setupTrim (juce::Slider&, juce::Label&, const juce::String& name);

    GoldDriveProcessor& processor;

    juce::ToggleButton active { "On" };
    juce::Slider gain, volume, treble, inTrim, outTrim;
    juce::Label gainL, volumeL, trebleL, inTrimL, outTrimL;
    std::unique_ptr<BA> aActive;
    std::unique_ptr<SA> aDrive, aVolume, aBlend, aIn, aOut;

    JUCE_DECLARE_NON_COPYABLE_WITH_LEAK_DETECTOR (GoldDriveEditor)
};
