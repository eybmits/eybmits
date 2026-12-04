// Exhaustive certificate for weighted tripod crossing objectives.
// See small-cores.md for the finite domain, support conventions and reductions.
#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <string_view>
#include <tuple>
#include <vector>
using namespace std;

using Mask = uint32_t;
using Order = vector<int>;
struct PairIndex {
  int bitCount;
  vector<vector<Mask>> bit;
  explicit PairIndex(int n) : bitCount(0), bit(n, vector<Mask>(n)) {
    for (int i = 0; i < n; ++i)
      for (int j = i + 1; j < n; ++j)
        bit[i][j] = bit[j][i] = Mask(1) << bitCount++;
  }
};
struct State {
  Mask mixed;
  vector<int> in, out;
  bool operator<(const State &other) const {
    return tie(mixed, in, out) < tie(other.mixed, other.in, other.out);
  }
};
int multiplicity(int a, int b) {
  return min(abs(a) + abs(b - 1), abs(a - 1) + abs(b));
}
vector<State> local(const Order &order, const Order &in, const Order &out,
                    const PairIndex &pairs, int cap) {
  int n = order.size(), count = 1;
  // Any pair of spirals in this collar costs at least |shift difference|-1.
  // A capped drawing can therefore use at most cap+2 consecutive levels.
  int radix = cap < 0 ? n : min(n, cap + 2);
  for (int i = 0; i < n; ++i)
    count *= radix;
  vector<int> position(pairs.bit.size());
  for (int i = 0; i < n; ++i)
    position[order[i]] = i;
  set<State> distinct;
  for (int code = 0; code < count; ++code) {
    vector<int> shifts(n);
    int q = code;
    for (int &s : shifts) {
      s = q % radix;
      q /= radix;
    }
    if (*min_element(shifts.begin(), shifts.end()) > 0)
      continue;
    auto d = [&](int a, int b) {
      return shifts[position[b]] - shifts[position[a]] +
             (position[b] < position[a]);
    };
    bool fits = true;
    State state{0, {}, {}};
    for (int a : in)
      for (int b : out) {
        int m = abs(d(a, b) - 1);
        if (m == 0)
          state.mixed |= pairs.bit[a][b];
        if (cap >= 0 && m > cap)
          fits = false;
      }
    if (!fits)
      continue;
    auto append = [&](const Order &edges, vector<int> &target) {
      for (int i : edges)
        for (int j : edges)
          if (i < j) {
            int value = d(i, j);
            target.push_back(cap < 0 && value != 0 && value != 1 ? 99 : value);
          }
    };
    append(in, state.in);
    append(out, state.out);
    distinct.insert(state);
  }
  return {distinct.begin(), distinct.end()};
}

struct Bits {
  vector<uint64_t> word;
  explicit Bits(int width) : word(((size_t(1) << width) + 63) / 64) {}
  bool has(Mask m) const { return (word[m / 64] >> (m % 64)) & 1; }
  void mark(Mask m) { word[m / 64] |= uint64_t(1) << (m % 64); }
  void closeDownward(int width) {
    for (int p = 0; p < min(6, width); ++p) {
      unsigned s = 1U << p;
      uint64_t lower = 0;
      for (unsigned k = 0; k < 64; ++k)
        if (!(k & s))
          lower |= uint64_t(1) << k;
      for (auto &q : word)
        q |= (q >> s) & lower;
    }
    for (int p = 6; p < width; ++p) {
      size_t stride = size_t(1) << (p - 6);
      for (size_t j = 0; j < word.size(); j += 2 * stride)
        for (size_t k = 0; k < stride; ++k)
          word[j + k] |= word[j + stride + k];
    }
  }
};

struct Indexed {
  int in, out;
  Mask mixed;
};

struct Profiles {
  map<vector<int>, int> ids;
  vector<vector<int>> values;
  int index(const vector<int> &v) {
    auto [it, inserted] = ids.emplace(v, static_cast<int>(values.size()));
    if (inserted)
      values.push_back(v);
    return it->second;
  }
};

vector<Indexed> indexStates(const vector<State> &states, Profiles &in,
                            Profiles &out) {
  vector<Indexed> result;
  for (const State &s : states)
    result.push_back({in.index(s.in), out.index(s.out), s.mixed});
  return result;
}

struct Within {
  bool fits = true;
  Mask protectedPairs = 0;
};
Within combine(const vector<int> &a, const vector<int> &b,
               const vector<Mask> &bits, int cap) {
  Within result;
  for (size_t p = 0; p < bits.size(); ++p) {
    int m = multiplicity(a[p], b[p]);
    if (m == 0)
      result.protectedPairs |= bits[p];
    else if (cap >= 0 && m > cap) {
      result.fits = false;
      break;
    }
  }
  return result;
}

vector<Mask> maximalSmall(const set<Mask> &all) {
  vector<Mask> m;
  for (auto i = all.rbegin(); i != all.rend(); ++i)
    if (none_of(m.begin(), m.end(), [&](Mask q) { return (q & *i) == *i; }))
      m.push_back(*i);
  return m;
}

// The free choices are the three local shift profiles. The W profile is
// independent of the A profile once the appropriate B and C sides are fixed.
vector<Mask> joined(const vector<State> &u, const vector<State> &v,
                    const vector<State> &w, const array<vector<Mask>, 3> &bits,
                    int cap, const PairIndex &pairs) {
  Profiles au, av, bv, cu;
  auto us = indexStates(u, cu, au), vs = indexStates(v, av, bv);
  vector<vector<Within>> mid(au.values.size());
  for (size_t i = 0; i < mid.size(); ++i)
    for (const auto &j : av.values)
      mid[i].push_back(combine(au.values[i], j, bits[0], cap));
  vector<vector<vector<Mask>>> ends(cu.values.size(),
                                    vector<vector<Mask>>(bv.values.size()));
  for (size_t i = 0; i < cu.values.size(); ++i)
    for (size_t j = 0; j < bv.values.size(); ++j) {
      set<Mask> possible;
      for (const auto &q : w) {
        Within b = combine(bv.values[j], q.in, bits[1], cap);
        Within c = combine(q.out, cu.values[i], bits[2], cap);
        if (b.fits && c.fits)
          possible.insert(q.mixed | b.protectedPairs | c.protectedPairs);
      }
      ends[i][j] = maximalSmall(possible);
    }
  Bits seen(pairs.bitCount);
  vector<Mask> all;
  for (const auto &x : us)
    for (const auto &y : vs) {
      Within a = mid[x.out][y.in];
      if (!a.fits)
        continue;
      Mask m = x.mixed | y.mixed | a.protectedPairs;
      for (Mask z : ends[x.in][y.out])
        if (!seen.has(m | z)) {
          seen.mark(m | z);
          all.push_back(m | z);
        }
    }
  return all;
}

// A star alternative may give up protections only on edges at its pivot.
// Enumerate its possible new protected neighbors, retaining all other old
// protections. The down-set table certifies each feasible alternative.
struct Star {
  unsigned gain, loss;
};
vector<Star> stars(Mask target, const Bits &bounded, const PairIndex &idx) {
  set<pair<unsigned, unsigned>> signatures;
  int n = idx.bit.size();
  for (int pivot = 0; pivot < n; ++pivot) {
    Mask incident = 0;
    unsigned old = 0;
    for (int j = 0; j < n; ++j) {
      incident |= idx.bit[pivot][j];
      if (target & idx.bit[pivot][j])
        old |= 1U << j;
    }
    Mask fixed = target & ~incident;
    if (!bounded.has(fixed))
      continue;
    for (unsigned subset = 0; subset < (1U << n); ++subset) {
      if (subset & (1U << pivot))
        continue;
      Mask proposed = fixed;
      for (int j = 0; j < n; ++j)
        if (subset & (1U << j))
          proposed |= idx.bit[pivot][j];
      if (bounded.has(proposed))
        signatures.insert({subset & ~old, old & ~subset});
    }
  }
  vector<Star> result;
  for (auto [g, l] : signatures)
    result.push_back({g, l});
  return result;
}
bool coveredByStars(const vector<Star> &choices) {
  for (Star x : choices)
    for (Star y : choices)
      if ((x.loss & ~y.gain) == 0 && (y.loss & ~x.gain) == 0)
        return true;
  return false;
}

int population(Mask m) { return __builtin_popcount(m); }
struct Threshold {
  Mask first, extra;
};

// On a fixed order write each vertex weight as a cumulative sum of nonnegative
// increments. For each monomial, count edges contributing once and twice.
vector<Threshold> thresholds(const vector<int> &order, const PairIndex &pairs) {
  int n = order.size();
  vector<Threshold> answer;
  for (int high = n - 1; high >= 0; --high)
    for (int low = high; low >= 0; --low) {
      Threshold q{0, 0};
      for (int i = low; i < n; i++)
        for (int j = max(i + 1, high); j < n; ++j) {
          Mask bit = pairs.bit[order[i]][order[j]];
          q.first |= bit;
          if (high != low && i >= high)
            q.extra |= bit;
        }
      if (q.first)
        answer.push_back(q);
    }
  return answer;
}

bool covers(Mask better, Mask old, const vector<Threshold> &rows) {
  Mask gains = better & ~old, losses = old & ~better;
  if (population(gains) < population(losses))
    return false;
  for (const auto &q : rows) {
    int g = population(gains & q.first) + population(gains & q.extra);
    int l = population(losses & q.first) + population(losses & q.extra);
    if (g < l)
      return false;
  }
  return true;
}

bool coveredOnWeightOrders(Mask target, const vector<Mask> &restricted,
                           const Bits &closure, const PairIndex &pairs) {
  vector<Mask> candidates;
  for (Mask m : restricted) {
    bool maximal = true;
    for (int p = 0; p < pairs.bitCount && maximal; ++p)
      if (!(m & (Mask(1) << p)) && closure.has(m | (Mask(1) << p)))
        maximal = false;
    if (maximal)
      candidates.push_back(m);
  }
  sort(candidates.begin(), candidates.end(), [&](Mask a, Mask b) {
    return make_pair(population(target & ~a), -population(a & ~target)) <
           make_pair(population(target & ~b), -population(b & ~target));
  });
  vector<int> order(pairs.bit.size());
  iota(order.begin(), order.end(), 0);
  vector<Mask> priorWitnesses;
  do {
    auto rows = thresholds(order, pairs);
    auto dominates = [&](Mask m) { return covers(m, target, rows); };
    if (any_of(priorWitnesses.begin(), priorWitnesses.end(), dominates))
      continue;
    auto found = find_if(candidates.begin(), candidates.end(), dominates);
    if (found == candidates.end())
      return false;
    priorWitnesses.push_back(*found);
  } while (next_permutation(order.begin(), order.end()));
  return true;
}

struct Counts {
  int layouts = 0, badSupport = 0, uncovered = 0;
  long long targets = 0, starProof = 0, coneProof = 0;
};
void classify(const vector<State> &uInf, const vector<State> &wInf,
              const vector<State> &uCap, const vector<State> &wCap,
              const Order &v, const array<Order, 3> &tubes,
              const array<vector<Mask>, 3> &bits, const PairIndex &idx,
              Counts &total, bool emitMasks) {
  const auto &a = tubes[0];
  const auto &b = tubes[1];
  auto restricted = joined(uCap, local(v, a, b, idx, 3), wCap, bits, 3, idx);
  auto unbounded = joined(uInf, local(v, a, b, idx, -1), wInf, bits, -1, idx);
  if (emitMasks) {
    for (Mask m : unbounded)
      cout << "pair " << m << '\n';
    for (Mask m : restricted)
      cout << "cap " << m << '\n';
    ++total.layouts;
    return;
  }
  Bits closed(idx.bitCount);
  for (Mask m : restricted)
    closed.mark(m);
  closed.closeDownward(idx.bitCount);
  set<Mask> missing;
  for (Mask m : unbounded)
    if (!closed.has(m))
      missing.insert(m);
  total.layouts++;
  if (missing.empty())
    return;
  total.badSupport++;
  auto difficult = maximalSmall(missing);
  total.targets += difficult.size();
  bool failed = false;
  for (Mask m : difficult) {
    if (coveredByStars(stars(m, closed, idx)))
      total.starProof++;
    else if (coveredOnWeightOrders(m, restricted, closed, idx))
      total.coneProof++;
    else {
      if (!failed)
        cout << "uncovered target " << m << " at V";
      if (!failed)
        for (int x : v)
          cout << " " << x;
      if (!failed)
        cout << "\n" << flush;
      failed = true;
    }
  }
  total.uncovered += failed;
}

bool leastRotation(const Order &word) {
  Order a = word;
  for (size_t i = 1; i < a.size(); ++i) {
    rotate(a.begin(), a.begin() + 1, a.end());
    if (a < word)
      return false;
  }
  return true;
}

int parseNatural(string_view text) {
  int value = -1;
  auto result = from_chars(text.data(), text.data() + text.size(), value);
  if (result.ec != errc{} || result.ptr != text.data() + text.size() ||
      value < 0)
    return -1;
  return value;
}

int main(int argc, char **argv) {
  const bool emitMasks = argc == 6 && string(argv[5]) == "--masks";
  if (argc != 4 && argc != 5 && !emitMasks) {
    cerr << "Usage: tripod-support count-UV count-VW count-WU [layout-index "
            "[--masks]]\n";
    return 1;
  }
  int na = parseNatural(argv[1]), nb = parseNatural(argv[2]),
      nc = parseNatural(argv[3]);
  if (min({na, nb, nc}) < 1 || max({na, nb, nc}) > 8)
    return 1;
  int n = na + nb + nc;
  if (n > 8)
    return 1;
  PairIndex idx(n);
  array<Order, 3> tubes;
  for (int i = 0; i < n; ++i)
    tubes[i < na ? 0 : (i < na + nb ? 1 : 2)].push_back(i);
  const auto &[a, b, c] = tubes;
  array<vector<Mask>, 3> bits;
  for (int i = 0; i < 3; i++)
    for (int x : tubes[i])
      for (int y : tubes[i])
        if (x < y)
          bits[i].push_back(idx.bit[x][y]);
  Counts total;
  int index = 0, selected = (argc >= 5 ? parseNatural(argv[4]) : -1);
  if (argc >= 5 && selected < 0)
    return 1;
  // At U enumerate the necklaces of its two colors, then name A and C
  // endpoints by their occurrence. At W start at C[0] and name the B's.
  Order colors(na, 0);
  colors.insert(colors.end(), nc, 1);
  do {
    if (!leastRotation(colors))
      continue;
    Order u;
    int ai = 0, ci = 0;
    for (int color : colors)
      u.push_back(color ? c[ci++] : a[ai++]);
    auto ui = local(u, c, a, idx, -1), uc = local(u, c, a, idx, 3);
    Order tail(nb, -1);
    tail.insert(tail.end(), c.begin() + 1, c.end());
    do {
      Order w{c.front()};
      int bi = 0;
      for (int e : tail)
        w.push_back(e < 0 ? b[bi++] : e);
      auto wi = local(w, b, c, idx, -1), wc = local(w, b, c, idx, 3);
      Order v = a;
      v.insert(v.end(), b.begin(), b.end());
      do {
        if (selected < 0 || selected == index)
          classify(ui, wi, uc, wc, v, tubes, bits, idx, total, emitMasks);
        ++index;
      } while (next_permutation(v.begin() + 1, v.end()));
    } while (next_permutation(tail.begin(), tail.end()));
  } while (next_permutation(colors.begin(), colors.end()));
  if (total.layouts == 0) {
    cerr << "layout index out of range\n";
    return 1;
  }
  if (emitMasks)
    return 0;
  cout << "signature " << na << "," << nb << "," << nc << "; layouts "
       << total.layouts << "; with protected-set obstruction "
       << total.badSupport << "; maximal obstructed targets " << total.targets
       << "; two-star comparisons " << total.starProof
       << "; weight-order comparisons " << total.coneProof
       << "; uncertified layouts " << total.uncovered << "\n";
  return total.uncovered ? 2 : 0;
}
