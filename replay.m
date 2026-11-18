% Regenerate the cost matrix C printed on page 32 of Gu & Shi (2024) and compare it with the
% paper.  Runs in MATLAB (rng('default') = Mersenne Twister, seed 5489) and in GNU Octave
% (which loads the same state from mt19937_seed5489_state.txt).
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
U = rand(9, 190);                     % 1710 draws, filled column by column
P = dlmread('Science-Progress-2024-PMC11539195-10.1177--00368504241285770-diagnosis-cost-matrix.csv', ',', 1, 1);

G = nan(9, 36);
for k = 2:36                          % matrix column k
  s = 36 + k;                         % stream column
  if k == 15, s = 189; end
  if k == 32, s = 190; end
  G(:, k) = U(:, s) / sum(U(:, s));
end

% cells that the recipe does not reproduce (row, column): the 11 listed in README.md
nr = [4 4; 8 16; 4 19; 7 23; 6 24; 8 24; 5 26; 8 27; 4 28; 1 35; 2 36];
claim = true(9, 36);
claim(:, 1) = false;                  % column 1 (test t1) has no generator
for q = 1:size(nr, 1), claim(nr(q, 1), nr(q, 2)) = false; end

same = floor(G * 1e4 + 0.5) == round(P * 1e4);
ok = nnz(same & claim);
n = nnz(claim);
if any(any(same(~claim & ~isnan(G))))
  disp('UNEXPECTED MATCH in a cell listed as differing');
end
fprintf('\n%d of %d claimed values reproduced in MATLAB/Octave.\n', ok, n);
