// Draws The Unicorn's face to a PNG and checks the diode controls and saved states.   FaceShot <file.png> [scale]
#include "PluginEditor.h"
#include <cstdio>

static int fails = 0;
#define CHECK(c, m) do { if (! (c)) { std::printf ("FAIL: %s\n", m); ++fails; } } while (0)

int main (int argc, char** argv)
{
    juce::ScopedJuceInitialiser_GUI gui;
    TheHorsemanProcessor p;
    p.setPlayConfigDetails (2, 2, 48000.0, 512);
    std::unique_ptr<juce::AudioProcessorEditor> ed (p.createEditor());
    auto* content = ed->getChildComponent (0);
    auto get = [&p] (const char* id) { return (int) p.apvts.getRawParameterValue (id)->load(); };
    auto settle = [] { juce::MessageManager::getInstance()->runDispatchLoopUntil (50); };

    for (auto* c : content->getChildren())
        CHECK (content->getLocalBounds().contains (c->getBounds()) && ! c->getBounds().isEmpty(), "every control is on the panel");

    juce::Array<juce::ComboBox*> boxes;
    juce::TextButton* link = nullptr;
    for (auto* c : content->getChildren())
    {
        if (auto* b = dynamic_cast<juce::ComboBox*> (c)) if (b->getNumItems() == 5) boxes.add (b);
        if (auto* b = dynamic_cast<juce::TextButton*> (c)) link = b;
    }
    CHECK (boxes.size() == 2 && link != nullptr, "two diode pickers and a link button");
    if (fails > 0) return 1;

    // a state from before the diode choices, saved now by taking them out
    juce::MemoryBlock current, old;
    p.getStateInformation (current);
    {
        auto xml = juce::AudioProcessor::getXmlFromBinary (current.getData(), (int) current.getSize());
        for (auto* id : { "diodea", "diodeb" }) if (auto* e = xml->getChildByAttribute ("id", id)) xml->removeChildElement (e, true);
        juce::AudioProcessor::copyXmlToBinary (*xml, old);
    }

    boxes[0]->setSelectedItemIndex (3, juce::sendNotificationSync); settle();
    CHECK (get ("diodea") == 3 && get ("diodeb") == 3 && boxes[1]->getSelectedItemIndex() == 3, "linked: one picker sets both sides");
    p.setStateInformation (old.getData(), (int) old.getSize()); settle();
    CHECK (get ("diodea") == 0 && get ("diodeb") == 0 && boxes[0]->getSelectedItemIndex() == 0, "an old session opens on germanium");

    link->triggerClick(); settle();
    boxes[1]->setSelectedItemIndex (2, juce::sendNotificationSync); settle();
    CHECK (get ("diodea") == 0 && get ("diodeb") == 2, "unlinked: each side is its own");
    p.getStateInformation (current);
    TheHorsemanProcessor q; q.setStateInformation (current.getData(), (int) current.getSize());
    CHECK ((int) q.apvts.getRawParameterValue ("diodeb")->load() == 2, "the diodes are saved with the session");

    const auto file = juce::File::getCurrentWorkingDirectory().getChildFile (argc > 1 ? argv[1] : "face.png");
    file.deleteFile();
    juce::FileOutputStream out (file);
    juce::PNGImageFormat().writeImageToStream (ed->createComponentSnapshot (ed->getLocalBounds(), true, argc > 2 ? (float) std::atof (argv[2]) : 1.5f), out);

    link->triggerClick(); settle();
    CHECK (get ("diodeb") == get ("diodea"), "linking again makes the sides equal");
    p.applyPreset (1); settle();
    CHECK (get ("diodea") == 0 && get ("diodeb") == 0, "a factory preset goes back to germanium");
    if (fails == 0) std::printf ("Face checks passed\n");
    return fails == 0 ? 0 : 1;
}
