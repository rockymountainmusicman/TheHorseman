#include "PluginProcessor.h"
#include "PluginEditor.h"

using APF = juce::AudioParameterFloat;
using APB = juce::AudioParameterBool;

juce::AudioProcessorValueTreeState::ParameterLayout GoldDriveProcessor::createLayout()
{
    juce::AudioProcessorValueTreeState::ParameterLayout layout;

    layout.add (std::make_unique<APB> (juce::ParameterID { "active", 1 }, "On", true));
    layout.add (std::make_unique<APF> (juce::ParameterID { "gain", 1 }, "Gain",
                                       juce::NormalisableRange<float> (0.f, 1.f), 0.3f));
    layout.add (std::make_unique<APF> (juce::ParameterID { "volume", 1 }, "Level",
                                       juce::NormalisableRange<float> (0.f, 1.f), 0.7f));
    layout.add (std::make_unique<APF> (juce::ParameterID { "treble", 1 }, "Treble",
                                       juce::NormalisableRange<float> (0.f, 1.f), 0.5f));
    layout.add (std::make_unique<APF> (juce::ParameterID { "intrim", 1 }, "Input Trim",
                                       juce::NormalisableRange<float> (-12.f, 24.f, 0.1f), 0.f));
    layout.add (std::make_unique<APF> (juce::ParameterID { "outtrim", 1 }, "Output Trim",
                                       juce::NormalisableRange<float> (-12.f, 12.f, 0.1f), 0.f));
    return layout;
}

GoldDriveProcessor::GoldDriveProcessor()
    : AudioProcessor (BusesProperties()
                          .withInput  ("Input",  juce::AudioChannelSet::stereo(), true)
                          .withOutput ("Output", juce::AudioChannelSet::stereo(), true)),
      apvts (*this, nullptr, "STATE", createLayout())
{
}

bool GoldDriveProcessor::isBusesLayoutSupported (const BusesLayout& l) const
{
    const auto in = l.getMainInputChannelSet(), out = l.getMainOutputChannelSet();
    const auto mono = juce::AudioChannelSet::mono(), stereo = juce::AudioChannelSet::stereo();
    if (out != mono && out != stereo) return false;
    // mono -> mono, stereo -> stereo, or mono -> stereo (one input feeds both channels)
    return in == out || (in == mono && out == stereo);
}

gold::ChannelParams GoldDriveProcessor::readParams() const
{
    auto get = [this] (const char* id) { return (double) apvts.getRawParameterValue (id)->load(); };
    gold::ChannelParams p;
    p.active  = get ("active") > 0.5;
    p.gain   = get ("gain");
    p.volume  = get ("volume");
    p.treble   = get ("treble");
    p.inGain  = juce::Decibels::decibelsToGain (get ("intrim"));
    p.outGain = juce::Decibels::decibelsToGain (get ("outtrim"));
    return p;
}

void GoldDriveProcessor::prepareToPlay (double sampleRate, int samplesPerBlock)
{
    oversampling = std::make_unique<juce::dsp::Oversampling<float>> (
        2, oversampleFactorLog2,
        juce::dsp::Oversampling<float>::filterHalfBandPolyphaseIIR, true, false);
    oversampling->initProcessing ((size_t) samplesPerBlock);
    setLatencySamples ((int) std::ceil (oversampling->getLatencyInSamples()));

    const auto p = readParams();
    for (auto& ch : channels)
    {
        ch.setTarget (p);
        ch.prepare (sampleRate * (1 << oversampleFactorLog2));
    }
}

void GoldDriveProcessor::processBlock (juce::AudioBuffer<float>& buffer, juce::MidiBuffer&)
{
    juce::ScopedNoDenormals noDenormals;
    const int numCh = juce::jmin (buffer.getNumChannels(), 2);

    // mono in, stereo out: feed the same signal to both channels
    if (getTotalNumInputChannels() == 1 && numCh == 2)
        buffer.copyFrom (1, 0, buffer, 0, 0, buffer.getNumSamples());

    const auto p = readParams();
    for (auto& ch : channels)
        ch.setTarget (p);

    juce::dsp::AudioBlock<float> block (buffer);
    auto in = block.getSubsetChannelBlock (0, (size_t) numCh);
    auto up = oversampling->processSamplesUp (in);

    for (int ch = 0; ch < numCh; ++ch)
    {
        auto* d = up.getChannelPointer ((size_t) ch);
        const size_t n = up.getNumSamples();
        for (size_t i = 0; i < n; ++i)
        {
            if ((i % subBlock) == 0) channels[ch].updateCoefficients();
            d[i] = (float) channels[ch].process ((double) d[i]);
        }
    }

    oversampling->processSamplesDown (in);
}

juce::AudioProcessorEditor* GoldDriveProcessor::createEditor() { return new GoldDriveEditor (*this); }

void GoldDriveProcessor::getStateInformation (juce::MemoryBlock& dest)
{
    if (auto xml = apvts.copyState().createXml())
        copyXmlToBinary (*xml, dest);
}

void GoldDriveProcessor::setStateInformation (const void* data, int size)
{
    if (auto xml = getXmlFromBinary (data, size))
        if (xml->hasTagName (apvts.state.getType()))
            apvts.replaceState (juce::ValueTree::fromXml (*xml));
}

juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter() { return new GoldDriveProcessor(); }
