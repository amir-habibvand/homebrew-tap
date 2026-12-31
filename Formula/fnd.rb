# typed: strict
# frozen_string_literal: true

# Homebrew formula. Copy it to Formula/fnd.rb in the repository "homebrew-tap".
# After tagging a new release, update url and sha256: curl -L <url> | shasum -a 256
class Fnd < Formula
  desc "Keyboard-first file search"
  homepage "https://github.com/amir-habibvand/fnd"
  url "https://github.com/amir-habibvand/fnd/archive/refs/tags/v0.1.1.tar.gz"
  sha256 "35ae599bfc18cf6347b1959dd7220a788e99c9f86ca3cefaf47b6df5791ccce3"
  license "GPL-3.0-only"
  head "https://github.com/amir-habibvand/fnd.git", branch: "main"

  bottle do
    root_url "https://github.com/amir-habibvand/fnd/releases/download/v0.1.1"
    sha256 cellar: :any_skip_relocation, arm64_sequoia: "1ddb50393422b893acfb25693d4c4cfde8b27496ef430b93333348aa01fd35b7"
    sha256 cellar: :any_skip_relocation, arm64_tahoe: "31652da0ff4ba15e88fdf0c95017dc62ab033825d0f0c0a98a77b72849ef942c"
  end

  depends_on "rust" => :build
  depends_on macos: :sonoma

  def install
    system "scripts/bundle.sh", prefix
    bin.install_symlink prefix/"Fnd.app/Contents/MacOS/Fnd" => "fnd"
  end

  def caveats
    <<~EOS
      Start Fnd with:
        fnd start
      Then press Control-Shift-F to find a file.

      To teach Claude Code, Codex and other AI agents to use it:
        fnd skill install
    EOS
  end

  test do
    ENV["FND_DIR"] = testpath/"settings"
    (testpath/"files").mkpath
    (testpath/"files/hello.txt").write "good morning"
    system bin/"fnd", "config", "set", "folders", testpath/"files"
    assert_match "hello.txt", shell_output("#{bin}/fnd -c morning")
  end
end
