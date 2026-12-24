// Host smoke test using Witch(hunt) Reader's SdCardFont and stdio storage shim.
#include "SdCardFont.h"
#include <cstdio>

int main(int argc, char** argv) {
    if (argc < 2) return 1;
    for (int i = 1; i < argc; ++i) {
        SdCardFont sample, control;
        if (!sample.load(argv[i]) || !control.load(argv[i]) ||
            !sample.hasTwoBitBitmaps()) return 2;
        // The reader always adds U+FFFD, absent in these fonts, once per slot.
        int baseline = control.prewarm("�", 15, false);
        int missed = sample.prewarm("青清者直真令為龍龘。書「海邊」——，！？EB Garamond 1926! café", 15, false);
        if (baseline != 4 || missed != baseline) {
            std::fprintf(stderr, "%s: control %d, sample %d\n", argv[i], baseline, missed);
            return 3;
        }
    }
    std::printf("Passed: %d\n", argc - 1);
}
